from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from hashlib import sha256, md5
from io import BytesIO
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, BadZipFile
import json
import re
import threading

import numpy as np
from pypdf import PdfReader

from checks import artifacts, load_tables, numeric_checks, table_compare, table_rows
from frame import BLOCKED, get, get_json, save
from rng import words

MIB = 1024**2
ZIP_CAP = 24*MIB
BUDGET = 64*MIB
OUT = Path("private/deposits")
DATA = {".dta", ".csv", ".xlsx"}
TABLE_OUT = {".log", ".tex", ".xlsx"}
CODE = {".do", ".r", ".py"}
README = re.compile(r"read\s*[-_ ]?me|data\s*[-_ ]?availability", re.I)
ARCHIVE = {".zip"}
UNSUPPORTED = {".gz", ".bz2", ".7z", ".rar", ".tar", ".tgz"}
DISK_LOCK = threading.Lock()
CAPS = {"code": (48,MIB), "readme": (12,MIB), "table": (3,8*MIB), "output": (8,MIB)}

@dataclass
class Asset:
    path: str
    size: int
    direct: dict | None
    member: object = None
    zipfile: ZipFile | None = None

    @property
    def ext(self):
        return PurePosixPath(self.path).suffix.lower()

def asset_path(entry):
    f = entry["dataFile"]
    name = f.get("originalFileName") or entry.get("label") or f["filename"]
    return "/".join(filter(None, (entry.get("directoryLabel"), name)))

def document(path, raw):
    if path.lower().endswith(".pdf"):
        return "\n".join((page.extract_text() or "") for page in PdfReader(BytesIO(raw)).pages)
    if path.lower().endswith((".docx", ".rtf", ".doc")):
        raise ValueError("unsupported README format")
    text = raw.decode("utf-8-sig", "replace")
    if "\x00" in text or not text.strip():
        raise ValueError("blank or binary text file")
    return text

def get_version(row):
    version = f'{row["majorVersion"]}.{row["minorVersion"]}'
    return get_json(f"/api/datasets/:persistentId/versions/{version}",
                    {"persistentId": row["global_id"]})

def retrieve(rank, row):
    dst = OUT / f"{rank:05d}"
    dst.mkdir(exist_ok=True)
    if (dst / "evidence.json").exists():
        cache = json.loads((dst / "evidence.json").read_text())
        retryable = (cache["status"].startswith("metadata_") or cache["status"] == "edge_pause_partial"
                     or (cache.get("transport_revision",1) < 2 and "http_403_curl_0" in cache["limitations"]))
        if not retryable:
            return cache["eligible"]
        Path(dst / "evidence.json").replace(dst / "prior_blocked.json")
    evidence = {"transport_revision":2, "rank": rank, "pid": row["global_id"], "eligible": False, "counts": {},
                "limitations": {}, "files": [], "candidates": []}
    stats = Counter()
    limitations = Counter()
    try:
        if (dst / "metadata.json").exists():
            version = json.loads((dst / "metadata.json").read_text())
        else:
            version = get_version(row)
    except (OSError, ValueError, KeyError) as exc:
        evidence["status"] = "metadata_" + (str(exc) if isinstance(exc,OSError) else type(exc).__name__)
        save(dst / "evidence.json", evidence)
        return False
    save(dst / "metadata.json", version)

    paths = []
    restricted = set()
    direct = []
    for entry in version["files"]:
        path = asset_path(entry)
        paths.append(path)
        if entry.get("restricted") or entry["dataFile"].get("restricted"):
            restricted.add(PurePosixPath(path).name.lower())
            limitations["repository_restricted"] += 1
            continue
        f = entry["dataFile"]
        size = f.get("originalFileSize") or f.get("filesize") or 0
        direct.append(Asset(path, size, entry))
    direct.sort(key=lambda asset: (asset.path.casefold(),asset.path))
    budget = [BUDGET]
    consumed = {}
    failures = set()
    bundled = {}

    def read(asset, cap):
        key = asset.path
        if key in consumed:
            cached = consumed[key]
            return cached if len(cached) <= cap else None
        if key in failures:
            return None
        if asset.size > cap or (asset.direct and asset.size > budget[0]):
            limitations["byte_cap"] += 1
            return None
        try:
            if key in bundled:
                content = bundled.pop(key)
            elif asset.direct:
                f = asset.direct["dataFile"]
                params = {"format": "original"} if f.get("originalFileName") else None
                content = get(f'/api/access/datafile/{f["id"]}', params, min(cap,budget[0]), retries=1)
                budget[0] -= len(content)
                content_type = content[:128].lower()
                if b"<html" in content_type or b"<!doctype html" in content_type:
                    limitations["non_file_response"] += 1
                    failures.add(key)
                    return None
            else:
                with asset.zipfile.open(asset.member) as item:
                    content = item.read(cap + 1)
                if len(content) > cap:
                    raise ValueError("expanded size exceeds cap")
        except (OSError, ValueError, BadZipFile, RuntimeError, NotImplementedError) as exc:
            failures.add(key)
            limitations[str(exc) if isinstance(exc, OSError) and str(exc).startswith("http_") else "unreadable"] += 1
            return None
        evidence["files"].append({"path": key, "bytes": len(content), "sha256": sha256(content).hexdigest()})
        if asset.ext not in ARCHIVE:
            consumed[key] = content
        return content

    assets = [item for item in direct if item.ext not in ARCHIVE]
    for asset in direct:
        if asset.ext in UNSUPPORTED:
            limitations["unsupported_archive"] += 1
        if asset.ext not in ARCHIVE:
            continue
        raw = read(asset, ZIP_CAP)
        if raw is None:
            limitations["zip_uninspected"] += 1
            continue
        try:
            archive = ZipFile(BytesIO(raw))
            for member in archive.infolist():
                inner = PurePosixPath(member.filename)
                if member.is_dir() or "__MACOSX" in inner.parts or inner.name.startswith("._"):
                    continue
                if inner.is_absolute() or ".." in inner.parts:
                    limitations["unsupported_zip_path"] += 1
                    continue
                path = f"{asset.path}!/{member.filename}"
                paths.append(path)
                if inner.suffix.lower() in ARCHIVE | UNSUPPORTED:
                    limitations["nested_archive"] += 1
                else:
                    assets.append(Asset(path, member.file_size, None, member, archive))
        except (BadZipFile, ValueError, NotImplementedError):
            limitations["malformed_zip"] += 1
    assets.sort(key=lambda asset: (asset.path.casefold(),asset.path))
    grouped = {
        "table": [a for a in assets if a.ext in DATA],
        "output": [a for a in assets if a.ext in TABLE_OUT],
        "code": [a for a in assets if a.ext in CODE],
        "readme": [a for a in assets if README.search(PurePosixPath(a.path).name)
                   and a.ext not in ARCHIVE | UNSUPPORTED | DATA | CODE],
    }
    # A documented file bundle can reduce API calls for bounded original files.
    # Accept a member only by unique full path and matching repository checksum.
    bundle_assets = []
    projected = {}
    for kind in ("code","table","readme","output"):
        limit, byte_cap = CAPS[kind]
        for a in [a for a in grouped[kind] if a.direct and 0 < a.size <= byte_cap][:limit]:
            projected[a.path] = a.size
            if a in bundle_assets:
                continue
            file_meta = a.direct["dataFile"]
            check = file_meta.get("checksum") or {}
            if check.get("type") in ("MD5","SHA-256") and check.get("value"):
                bundle_assets.append(a)
    reserved = sum(a.size for a in bundle_assets)
    if (grouped["table"] and grouped["code"] and 2 <= len(bundle_assets) <= 72
            and reserved <= 20*MIB and sum(projected.values()) + 2*MIB < budget[0]):
        ids = ",".join(str(a.direct["dataFile"]["id"]) for a in bundle_assets)
        try:
            raw_bundle = get("/api/access/datafiles/" + ids, {"format":"original"},
                             cap=min(reserved+MIB,budget[0]), retries=0)
            budget[0] -= len(raw_bundle)
            with ZipFile(BytesIO(raw_bundle)) as bundle:
                entry_count = Counter(info.filename for info in bundle.infolist())
                for a in bundle_assets:
                    if entry_count[a.path] != 1:
                        continue
                    info = bundle.getinfo(a.path)
                    if info.file_size != a.size:
                        continue
                    piece = bundle.read(info)
                    check = a.direct["dataFile"]["checksum"]
                    digest = (md5(piece) if check["type"] == "MD5" else sha256(piece)).hexdigest()
                    if digest.lower() == check["value"].lower():
                        bundled[a.path] = piece
                        stats["bundled_files"] += 1
        except (OSError, BadZipFile, RuntimeError, NotImplementedError, ValueError) as exc:
            limitations["bundle_unavailable"] += 1

    texts = {"code": [], "readme": []}
    tables = []
    vector_pieces = []
    vector_map = []
    cursor = 0

    if grouped["table"] and grouped["code"]:
        for kind in ("code", "table", "readme", "output"):
            if kind == "table" and not texts["code"] or kind in ("readme","output") and not tables:
                break
            limit, byte_cap = CAPS[kind]
            for asset in grouped[kind]:
                usable = stats[kind+"_files"]
                if usable >= limit:
                    limitations[kind+"_file_limit"] += 1
                    continue
                raw = read(asset, byte_cap)
                if raw is None:
                    continue
                if kind in texts:
                    try:
                        text = document(asset.path,raw)
                    except Exception:
                        limitations[kind+"_parse"] += 1
                        continue
                    if text.strip():
                        stats[kind+"_files"] += 1
                        texts[kind].append((asset.path, text))
                elif kind == "table":
                    try:
                        frames = [t for t in load_tables(asset.path,raw) if not t.frame.empty]
                    except Exception:
                        limitations["table_parse"] += 1
                        continue
                    if frames:
                        stats["table_files"] += 1
                        tables.extend(frames)
                else:
                    try:
                        rows = table_rows(asset.path,raw)
                    except Exception:
                        limitations["output_parse"] += 1
                        continue
                    stats["output_files"] += 1
                    stats["summary_rows"] += len(rows)
                    linked, found = table_compare(asset.path, rows, tables)
                    stats["linked_summary_rows"] += linked
                    evidence["candidates"].extend(found)

    evidence["eligible"] = bool(tables and texts["code"])
    evidence["status"] = "eligible" if evidence["eligible"] else "no_usable_table_and_script"
    if evidence["eligible"]:
        evidence["candidates"].extend(artifacts(texts["code"],paths,restricted))
        for table in tables:
            stats["tables"] += 1
            stats["examined_rows"] += len(table.frame)
            stats["partial_tables"] += not table.complete
            numeric_count = sum(1 for dtype in table.frame.dtypes if np.issubdtype(dtype, np.number)) if all(
                isinstance(dtype,np.dtype) for dtype in table.frame.dtypes) else len(table.numbers())
            stats["numeric_column_cap_tables"] += numeric_count > 160
            comparisons, found = numeric_checks(table)
            stats["compared_pairs"] += comparisons
            evidence["candidates"].extend(found)
            for name, vector in table.numbers():
                x = words(vector)
                valid = x != 0
                edge = np.flatnonzero(np.diff(np.r_[False,valid,False]))
                stats["numeric_columns"] += 1
                for lo, hi in zip(edge[::2], edge[1::2]):
                    if hi-lo < 8:
                        continue
                    n = int(hi-lo)
                    stats["rng_windows"] += n-7
                    vector_map.append({"start": cursor, "stop": cursor+n, "row": int(lo), "variable": name,
                                       "path": table.path, "sheet": table.sheet})
                    vector_pieces.extend((x[lo:hi], np.array([0],dtype=np.uint32)))
                    cursor += n+1
        save(dst / "documents.json", texts)
        if vector_pieces:
            with DISK_LOCK:
                disk_bytes = sum(f.stat().st_size for f in Path(".").rglob("*") if f.is_file() and not f.is_symlink())
                if disk_bytes + cursor*4 > 4_500_000_000:
                    raise RuntimeError("bounded workspace storage exhausted before RNG scan")
                np.concatenate(vector_pieces).tofile(dst / "float_words.bin")
                save(dst / "float_map.json", vector_map)
        elif (dst / "float_words.bin").exists():
            (dst / "float_words.bin").replace(dst / "prior_work_words.bin")
            (dst / "float_map.json").replace(dst / "prior_work_map.json")
    evidence["counts"] = dict(stats)
    evidence["limitations"] = dict(limitations)
    evidence["downloaded_bytes"] = BUDGET - budget[0]
    if BLOCKED.is_set():
        evidence["status"] = "edge_pause_partial"
    save(dst / "evidence.json", evidence)
    return evidence["eligible"] and not BLOCKED.is_set()

def main():
    manifest = json.loads(Path("FREEZE_MANIFEST.json").read_text())
    for path, digest in manifest["sha256"].items():
        if sha256(Path(path).read_bytes()).hexdigest() != digest:
            raise ValueError("frozen input changed")
    controls = json.loads(Path("results/rng_controls.json").read_text())
    if not controls["pass"]:
        raise ValueError("positive or negative RNG gate failed")
    rows = json.loads(Path("private/frame.json").read_text())
    OUT.mkdir(exist_ok=True)
    selected = []
    inspected = []
    batch_size = 16
    with ThreadPoolExecutor(max_workers=8) as pool:
        for first in range(0,len(rows),batch_size):
            ranks = list(range(first,min(first+batch_size,len(rows))))
            flags = pool.map(retrieve,ranks,[rows[r] for r in ranks])
            for rank, flag in zip(ranks,flags):
                inspected.append(rank)
                if flag:
                    selected.append(rank)
                if len(selected) >= 200:
                    break
            save("private/selection.json", {"selected": selected, "screened": inspected})
            print(f"Screened {len(inspected)} deposits, eligible {len(selected)}",flush=True)
            if len(selected) >= 200 or BLOCKED.is_set():
                break

if __name__ == "__main__":
    main()

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode
from zoneinfo import ZoneInfo
import json
import subprocess
import threading
import os
import time

BASE = "https://dataverse.harvard.edu"
LOCK = threading.Lock()
NEXT_REQUEST = 0.0
BLOCKED = threading.Event()

def pace():
    global NEXT_REQUEST
    pause = float(os.environ.get("ARCHIVE_REQUEST_INTERVAL", "0"))
    if not pause:
        return
    with LOCK:
        if BLOCKED.is_set():
            raise OSError("archive_access_paused")
        delay = NEXT_REQUEST - time.monotonic()
        if delay > 0:
            time.sleep(delay)
        NEXT_REQUEST = time.monotonic() + pause

def save(path, obj):
    dest = Path(path)
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(dest)

def get(path, params=None, cap=24 * 1024**2, retries=2):
    url = BASE + path + ("?" + urlencode(params) if params else "")
    cmd = ["curl", "--silent", "--show-error", "--location", "--proto", "=https",
           "--proto-redir", "=https", "--max-time", "40", "--connect-timeout", "9",
           "--max-filesize", str(cap), "--write-out", "\n%{http_code}", url]
    for attempt in range(retries + 1):
        pace()
        run = subprocess.run(cmd, capture_output=True)
        body, _, status = run.stdout.rpartition(b"\n")
        if not run.returncode and status == b"200":
            return body
        code = int(status) if status.isdigit() else 0
        if (code == 429 or (code == 403 and b"<h1>403 Forbidden</h1>" in body)):
            if os.environ.get("ARCHIVE_REQUEST_INTERVAL"):
                BLOCKED.set()
            raise OSError(f"archive_edge_{code}")
        if code in (401, 403, 404, 451) or run.returncode == 63:
            break
        if attempt < retries:
            time.sleep(2 ** attempt)
    raise OSError(f"http_{code}_curl_{run.returncode}")

def get_json(path, params=None):
    data = json.loads(get(path, params))
    if data["status"] != "OK":
        raise ValueError("non-OK API response")
    return data["data"]

def enumerate_collection(alias):
    found = []
    while True:
        result = get_json("/api/search", {"q": "*", "type": "dataset", "subtree": alias,
                   "fq": "publicationDate:[2020 TO 2026]", "sort": "name", "order": "asc",
                   "per_page": 100, "start": len(found)})
        found.extend(result["items"])
        if len(found) >= result["total_count"]:
            break
        if not result["items"]:
            raise ValueError("archive pagination ended before reported total")
    return alias, found

def priority(pid):
    return sha256(("20261217\n" + pid.lower()).encode()).hexdigest()

if __name__ == "__main__":
    collections = json.loads(Path("private/collections.json").read_text())
    with ThreadPoolExecutor(max_workers=5) as pool:
        records = dict(pool.map(enumerate_collection, collections))
    save("private/frame_raw.json", records)
    dedup = {}
    for alias, entries in records.items():
        for entry in entries:
            if entry["versionState"] != "RELEASED":
                continue
            date = datetime.fromisoformat(entry["published_at"]).astimezone(ZoneInfo("America/New_York")).date()
            if not "2020-01-01" <= str(date) <= "2026-12-17":
                continue
            key = entry["global_id"].lower()
            record = dedup.get(key)
            if record is None:
                entry["collections"] = [alias]
                dedup[key] = entry
            else:
                if alias not in record["collections"]:
                    record["collections"].append(alias)
                if (entry["majorVersion"], entry["minorVersion"]) > (record["majorVersion"], record["minorVersion"]):
                    entry["collections"] = record["collections"]
                    dedup[key] = entry
    frame = sorted(dedup.values(), key=lambda row: priority(row["global_id"]))
    save("private/frame.json", frame)
    print(f"{len(frame)} unique released records")

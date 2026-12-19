from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from io import BytesIO
from pathlib import PurePosixPath
from zipfile import ZipFile
import re

import numpy as np
import pandas as pd
from openpyxl import load_workbook

ROW_CAP = 100_000
COL_CAP = 160
STAT = {"n": "n", "obs": "n", "observations": "n", "mean": "mean", "average": "mean",
        "std. dev.": "sd", "sd": "sd", "std dev": "sd", "min": "min", "max": "max"}
NUM = r"[-+]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][-+]?[0-9]+)?"
SOURCE = re.compile(r"(?im)^\s*(?:[%#]\s*)?(?:source(?: dataset)?|dataset)\s*:\s*([^\n\r]+?\.(?:dta|csv|xlsx))(?:\s*::\s*([^\r\n]+))?\s*$")
LITERAL = re.compile(r'''(?ix)["']([^"'\n]+?\.(?:dta|csv|xlsx|rds|rdata|sav|parquet|txt))["']|\b([A-Za-z0-9_./-]+\.(?:dta|csv|xlsx|rds|rdata|sav|parquet))\b''')
INTEREST = re.compile(r"monte[ -]carlo|simulat|bootstrap|placebo|synthetic|confidential|proprietary|restricted|licen[cs]e|data use agreement|access request", re.I)
INPUT = re.compile(r"^\s*(?:[.]\s*)?(?:(?:qui(?:etly)?|cap(?:ture)?)\s+)*(?:use\b|(?:import\s+(?:delimited|excel))\b|(?:merge|append)\b.*?\busing\b)|\b(?:read[._](?:csv|stata|dta|excel|table|rds|parquet)|readRDS|fread)\s*\(", re.I)
OUTPUT = re.compile(r"^\s*(?:(?:qui(?:etly)?|cap(?:ture)?)\s+)*(?:save(?:old)?\b|export\b)|\b(?:write[._]|saveRDS|to_(?:stata|csv|excel|parquet))", re.I)

@dataclass
class Table:
    path: str
    sheet: str
    frame: pd.DataFrame
    nrows: int
    complete: bool

    def array(self, series):
        return series.to_numpy(dtype=np.float64, na_value=np.nan)

    def numbers(self):
        idx = [i for i, dtype in enumerate(self.frame.dtypes)
               if pd.api.types.is_numeric_dtype(dtype) and not pd.api.types.is_complex_dtype(dtype)]
        return [(str(self.frame.columns[i]), self.array(self.frame.iloc[:, i])) for i in idx[:COL_CAP]]

def workbook_stream(raw):
    stream = BytesIO(raw)
    with ZipFile(stream) as container:
        if sum(part.file_size for part in container.infolist()) > 192 * 1024**2:
            raise ValueError("expanded workbook exceeds in-memory parsing budget")
    stream.seek(0)
    return load_workbook(stream, read_only=True, data_only=True, keep_links=False)

def load_tables(path, raw):
    stream = BytesIO(raw)
    ext = PurePosixPath(path).suffix.lower()
    if ext == ".dta":
        with pd.read_stata(stream, iterator=True, convert_categoricals=False, convert_dates=False) as reader:
            frame = reader.read(nrows=ROW_CAP+1)
        yield Table(path, "", frame.iloc[:ROW_CAP], len(frame), len(frame) <= ROW_CAP)
    elif ext == ".csv":
        frame = pd.read_csv(stream, nrows=ROW_CAP+1, float_precision="round_trip")
        yield Table(path, "", frame.iloc[:ROW_CAP], len(frame), len(frame) <= ROW_CAP)
    else:
        book = workbook_stream(raw)
        try:
            for sheet in book:
                rows = sheet.values
                header = next(rows, None)
                if not header:
                    continue
                sample = []
                for row in rows:
                    sample.append(row)
                    if len(sample) > ROW_CAP:
                        break
                yield Table(path, sheet.title, pd.DataFrame(sample[:ROW_CAP], columns=header),
                            len(sample), len(sample) <= ROW_CAP)
        finally:
            book.close()

def numeric_checks(table):
    candidates = []
    eligible = {}
    for name, vector in table.numbers():
        finite = np.isfinite(vector)
        if finite.sum() < 30:
            continue
        group = eligible.setdefault(np.packbits(finite).tobytes(), [])
        vector = vector[finite]
        if len(np.unique(vector)) >= 12:
            group.append((name, vector))
    comparisons = 0
    for group in eligible.values():
        for i, (left, x) in enumerate(group):
            lo, hi = np.argmin(x), np.argmax(x)
            sample = np.arange(0, len(x), max(1, len(x)//47))
            for right, y in group[:i]:
                comparisons += 1
                a = (y[hi] - y[lo]) / (x[hi] - x[lo])
                tolerance = 1e-7 * np.ptp(y)
                if not np.isfinite(a) or not a or not np.isfinite(tolerance):
                    continue
                r0 = y[lo]
                if np.max(np.abs((y[sample] - r0) - a * (x[sample] - x[lo]))) > tolerance:
                    continue
                residual = np.max(np.abs((y - r0) - a * (x - x[lo])))
                if residual <= tolerance:
                    exact = np.array_equal(x, y)
                    candidates.append({"kind": "duplicate", "path": table.path, "sheet": table.sheet,
                                       "variables": [left, right], "n": len(x),
                                       "type": "exact" if exact else "affine", "slope": float(a),
                                       "offset": float(r0 - a*x[lo]), "residual": float(residual),
                                       "possibly_truncated": not table.complete})
    return comparisons, candidates

def interval(text):
    if isinstance(text, str) and not re.fullmatch(NUM, text.strip().replace(",", "")):
        return None
    try:
        number = Decimal(str(text).strip().replace(",", ""))
        if not number.is_finite() or abs(number.adjusted()) > 200:
            return None
        half = Decimal(5).scaleb(number.as_tuple().exponent-1)
        return float(number-half), float(number+half)
    except (InvalidOperation, ValueError):
        return None

def table_rows(path, raw):
    ext = PurePosixPath(path).suffix.lower()
    blocks = []
    text = raw.decode("utf-8", "replace") if ext != ".xlsx" else ""
    if ext == ".log":
        active = None
        header = False
        for line in text.splitlines():
            command = re.match(r"^\.\s+(.*)$", line)
            if command:
                cmd = command.group(1).strip()
                if match := re.fullmatch(r'''use\s+(?:"([^"]+)"|([^\s,]+))(?:\s*,\s*clear)?''', cmd, re.I):
                    active = match.group(1) or match.group(2)
                    header = False
                elif re.fullmatch(r"summ?(?:arize)?(?:\s+[\w ]+)?", cmd, re.I):
                    header = False
                else:
                    active = None
                    header = False
            if re.match(r"^\s*Variable\s*\|\s*Obs\s+Mean\s+Std. dev.\s+Min\s+Max", line, re.I):
                header = True
            if header and (match := re.fullmatch(r"\s*([\w~]+)\s*\|\s*(.*?)\s*", line)):
                vals = match.group(2).split()
                if len(vals) == 5:
                    blocks.append((match.group(1), dict(zip(("n","mean","sd","min","max"), vals)), active, ""))
        return blocks

    if ext == ".tex":
        rows = []
        for line in text.splitlines():
            if "&" in line and r"\\" in line:
                rows.append([cell.strip(" $") for cell in line.split(r"\\",1)[0].split("&")])
        spreadsheet_rows = [(rows, "")]
        match = SOURCE.search(text.replace(r"\_", "_"))
        source = (match.group(1), match.group(2) or "") if match else (None, "")
    else:
        book = workbook_stream(raw)
        try:
            spreadsheet_rows = []
            for sheet in book:
                rows = []
                for i,row in enumerate(sheet.values):
                    if i >= 1000:
                        break
                    rows.append(row)
                spreadsheet_rows.append((rows, sheet.title))
        finally:
            book.close()
        source = (None, "")
    for rows, _ in spreadsheet_rows:
        schema = {}
        link = source
        for row in rows:
            cells = [str(x or "").strip() for x in row]
            match = SOURCE.fullmatch(cells[0]) if cells else None
            if match:
                link = match.group(1), match.group(2) or ""
            fields = {i: STAT[c.lower()] for i,c in enumerate(cells[1:], 1) if c.lower() in STAT}
            if len(set(fields.values())) >= 3:
                schema = fields
                continue
            if cells and cells[0] and schema:
                vals = {key: cells[i] for i,key in schema.items() if i < len(cells) and interval(cells[i])}
                if len(vals) >= 3:
                    blocks.append((cells[0], vals, *link))
    return blocks

def table_compare(output_path, rows, tables):
    candidates = []
    linked = 0
    for variable, values, source, sheet in rows:
        bounds = {key: v for key, text in values.items() if (v := interval(text))}
        failures = []
        for left, right in (("min", "max"), ("min", "mean"), ("mean", "max")):
            if left in bounds and right in bounds and bounds[left][0] > bounds[right][1]:
                failures.append(left + "_above_" + right)
        for name in ("n", "sd"):
            if name in bounds and bounds[name][1] < 0:
                failures.append("negative_" + name)
        if failures:
            candidates.append({"kind": "summary_feasibility", "path": output_path, "variables": [variable],
                               "failures": failures, "printed": values})
        if not source or any(c in source for c in "$`*?%") or "n" not in bounds:
            continue
        normalized = source.replace("\\", "/").lower()
        matching = [t for t in tables if (t.path.lower() == normalized or
                    ("/" not in normalized and PurePosixPath(t.path.lower()).name == normalized))
                    and t.sheet.lower() == sheet.lower() and t.complete]
        if len(matching) != 1:
            continue
        numbers = dict(matching[0].numbers())
        if variable not in numbers:
            continue
        vector = numbers[variable]
        vector = vector[np.isfinite(vector)]
        if len(vector) < 2 or not bounds["n"][0] <= len(vector) <= bounds["n"][1]:
            continue
        stats = {"mean": np.mean(vector), "sd": np.std(vector, ddof=1), "min": min(vector), "max": max(vector)}
        if not (bounds.keys() & stats.keys()):
            continue
        linked += 1
        discrep = {stat: float(val) for stat,val in stats.items() if stat in bounds and
                    not bounds[stat][0] <= val <= bounds[stat][1]}
        if discrep:
            candidates.append({"kind": "summary_link", "path": output_path, "data_path": matching[0].path,
                               "variables": [variable], "printed": values, "computed": discrep})
    return linked, candidates

def refs(lines):
    for line in lines:
        for match in LITERAL.finditer(line):
            path = (match.group(1) or match.group(2)).strip()
            name = PurePosixPath(path.replace("\\", "/")).name.lower()
            if not name or any(c in name for c in "$`{}*?<>"):
                continue
            yield name, line.strip()[:350]

def artifacts(texts, paths, restricted):
    present = {PurePosixPath(p.replace("\\", "/")).name.lower() for p in paths}
    outputs = set()
    for _, text in texts:
        outputs.update(name for name, _ in refs(line for line in text.splitlines() if OUTPUT.search(line)))
    flags = {}
    for path, text in texts:
        for name, line in refs(line for line in text.splitlines() if INPUT.search(line)):
            if name in present and name not in restricted:
                continue
            if name not in outputs:
                flags.setdefault(name, {"kind": "restricted_input" if name in restricted else "missing_input",
                                        "path": path, "target": name, "line": line})
    return list(flags.values())

from bisect import bisect_right
from pathlib import Path
import json

import numpy as np

from frame import save
from rng import scan

if __name__ == "__main__":
    selection = json.loads(Path("private/selection.json").read_text())
    paths = []
    package_starts = []
    count = 0
    for rank in selection["selected"]:
        path = Path("private/deposits") / f"{rank:05d}" / "float_words.bin"
        if path.exists():
            size = path.stat().st_size
            if size % 4:
                raise ValueError("partial float word")
            paths.append((rank,path))
            package_starts.append(count)
            count += size//4
    values = np.empty(count, dtype=np.uint32)
    for (_, path), start in zip(paths, package_starts):
        chunk = np.memmap(path, mode="r", dtype=np.uint32)
        values[start:start+len(chunk)] = chunk
    raw_hits = scan(values, Path("private/rng_hits.tsv"))
    candidates = {}
    maps = {}
    for absolute, engine, seed, offset in raw_hits:
        package = bisect_right(package_starts,absolute)-1
        rank, path = paths[package]
        start = absolute - package_starts[package]
        if rank not in maps:
            match_map = json.loads(path.with_name("float_map.json").read_text())
            maps[rank] = match_map, [m["start"] for m in match_map]
        match_map, starts = maps[rank]
        item = match_map[bisect_right(starts,start)-1]
        if not item["start"] <= start <= item["stop"]-8:
            raise ValueError("match crosses a series boundary")
        row = item["row"] + start - item["start"]
        group = candidates.setdefault(rank, {})
        key = (item["path"],item["sheet"],item["variable"])
        case = group.setdefault(key,{"kind":"rng", "path":item["path"], "sheet":item["sheet"],
                                      "variables":[item["variable"]],"hits":[]})
        case["hits"].append({"row":row,"engine":engine,"seed":seed,"offset":offset})
    save("private/rng_cases.json", {rank:list(group.values()) for rank,group in candidates.items()})
    save("private/rng_run_summary.json", {"packages":len(paths),"input_words":count,
                                         "matched_windows":len(raw_hits),"packages_with_matches":len(candidates)})

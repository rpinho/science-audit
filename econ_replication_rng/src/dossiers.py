"""Create candidate dossiers with publication markers removed before adjudication."""
from hashlib import sha256
from pathlib import Path, PurePosixPath
import hmac
import json
import re
import secrets

from checks import INTEREST, LITERAL
from frame import save

CONFIDENTIAL = re.compile(r"confidential|proprietary|restricted|licen[cs]ed|non[- ]public|data use agreement", re.I)
SIMULATION = re.compile(r"monte[ -]carlo|simulat(?:e|ed|ion)|bootstrap|placebo|synthetic",re.I)
EMPIRICAL = re.compile(r"survey|administrative|observed|original data|raw data|collected", re.I)
WRITES = re.compile(r"\b(?:save|saveold|write[_.]\w+|export|to_(?:stata|csv|excel))\b", re.I)
GENERATOR = re.compile(r"\b(?:runiform(?:_\w+)?|rnormal(?:_\w+)?|runif|sample|simulate|bsample|bootstrap|rnorm)\s*\(?", re.I)
ASSIGN = re.compile(r"(?i)^\s*(?:generate|gen|replace|clonevar)\s+(?:(?:byte|int|long|float|double)\s+)?(\w+)\s*=\s*(\w+)(?:\s*\*\s*([-+]?\d+(?:\.\d+)?))?(?:\s*([+-])\s*(\d+(?:\.\d+)?))?\s*(?://.*)?$")
REGISTRY = re.compile(r"\b(?:doi:\s*)?10\.\d{4,9}/[^\s<>{}\"']+|https?://\S+|\b[\w.+-]+@[\w.-]+\.\w+\b",re.I)

def read(path):
    return json.loads(Path(path).read_text())

def token(salt, *parts):
    return hmac.new(salt,"\n".join(map(str,parts)).encode(), sha256).hexdigest()[:20]

def marker_text(text, record, paths):
    marks = []
    title = record.get("name","").strip()
    if title:
        marks.extend((title, re.sub(r'^replication (?:data|files|code)(?: and \w+)? (?:for|of)[: ]+', "", title, flags=re.I).strip("\"'“”")))
    for author in record.get("authors",[]):
        marks.append(author)
        if ", " in author:
            last, first = author.split(", ",1)
            marks.append(first + " " + last)
            if len(last) >= 4:
                marks.append(last)
    marks.extend(filter(None,[record.get("global_id"),record.get("name_of_dataverse"),record.get("publisher")]))
    marks.extend(str((pub.get("citation") or "")) for pub in record.get("publications",[]) if isinstance(pub,dict))
    stripped = REGISTRY.sub("[reference]",text)
    marks.extend(paths)
    for marker in sorted({m for m in marks if m and len(m)>3},key=len,reverse=True):
        stripped = re.sub(re.escape(marker),"[redacted]",stripped, flags=re.I)
    stripped = re.sub(r'(?i)(?:\bby|\bauthors?)\s*:\s*[^;]+', "[credit removed]", stripped)
    return stripped

def basename(path):
    return PurePosixPath(path.replace("\\","/")).name

def nearby_context(texts, case):
    name = basename(case.get("target") or case.get("data_path") or case.get("path",""))
    variables = case.get("variables",[])
    names = [v for v in [name,*variables] if len(v)>1]
    linked_re = re.compile("|".join(r"(?<![\w.])"+re.escape(n)+r"(?!\w)" for n in names),re.I) if names else re.compile(r"(?!)")
    file_re = re.compile(re.escape(name),re.I) if name else re.compile(r"(?!)")
    linked_sim = []
    linked_access = []
    derivation = []
    linked_raw = []
    snippets = []
    for kind in ("readme","code"):
        for path,text in texts[kind]:
            lines = text.splitlines()
            for i,line in enumerate(lines):
                if not linked_re.search(line):
                    continue
                local = " ".join(x.strip() for x in lines[max(0,i-1):i+2])
                if INTEREST.search(local) or kind == "readme":
                    if len(snippets) < 14:
                        snippets.append(local[:500])
                if file_re.search(line):
                    referenced = {basename(m.group(1) or m.group(2)).lower() for m in LITERAL.finditer(local)}
                    only_named_target = not referenced or referenced == {name.lower()}
                    annotation = local if only_named_target else line
                    if kind == "readme" and SIMULATION.search(annotation):
                        linked_sim.append(annotation)
                    if kind == "readme" and CONFIDENTIAL.search(annotation):
                        linked_access.append(annotation)
                    if kind == "readme" and EMPIRICAL.search(annotation):
                        linked_raw.append(annotation)
                    if kind == "code" and WRITES.search(line) and SIMULATION.search(local) and GENERATOR.search(local):
                        linked_sim.append(local)
                if kind != "code" or case["kind"] != "duplicate":
                    continue
                match = ASSIGN.fullmatch(line)
                if not match:
                    continue
                target, source, a, sign, b = match.groups()
                if [target,source] not in [variables,variables[::-1]]:
                    continue
                slope, offset = float(a or 1), (-1 if sign == "-" else 1)*float(b or 0)
                if [source,target] != variables:
                    if not slope:
                        continue
                    slope, offset = 1/slope, -offset/slope
                # A code assignment is sufficient here only when the same script names
                # the specific data artifact as an output.
                if any(WRITES.search(other) and file_re.search(other) for other in lines):
                    derivation.append({"slope":slope,"offset":offset,"text":line[:350]})
    return linked_sim,linked_access,linked_raw,derivation,snippets

if __name__ == "__main__":
    selected = read("private/selection.json")["selected"]
    frame = read("private/frame.json")
    rng = read("private/rng_cases.json")
    keyfile = Path("private/blind.key")
    if not keyfile.exists():
        keyfile.write_bytes(secrets.token_bytes(32))
    key = keyfile.read_bytes()
    dossiers = []
    linkage = {}
    for rank in selected:
        root = Path("private/deposits") / f"{rank:05d}"
        evidence = read(root / "evidence.json")
        texts = read(root / "documents.json")
        metadata = read(root / "metadata.json")
        paths = [basename(x["path"]) for x in evidence["files"]]
        paths += [x["dataFile"]["filename"] for x in metadata["files"]]
        for i,case in enumerate(evidence["candidates"]+rng.get(str(rank),[])):
            blind = token(key,rank,i)
            linkage[blind] = {"rank":rank,"candidate":i}
            sim,access,empirical,derived,snippets = nearby_context(texts,case)
            clean = lambda x: marker_text(x,frame[rank],paths)
            packet = {"blind":blind, "kind":case["kind"],
                      "evidence": {k:case[k] for k in ("n","type","slope","offset","residual",
                                      "possibly_truncated","failures") if k in case},
                      "linked_simulation":list(dict.fromkeys(clean(t[:500]) for t in sim)),
                      "linked_access":list(dict.fromkeys(clean(t[:500]) for t in access)),
                      "linked_empirical":list(dict.fromkeys(clean(t[:500]) for t in empirical)),
                      "linked_derivation":[{**x,"text":clean(x["text"])} for x in derived],
                      "context":list(dict.fromkeys(clean(t) for t in snippets)),
                      "readme_available":bool(texts["readme"])}
            if "line" in case:
                packet["literal_reference_context"] = clean(case["line"])
            dossiers.append(packet)
    save("private/dossiers_blind.json", sorted(dossiers,key=lambda x:x["blind"]))
    save("private/dossier_key.json", linkage)

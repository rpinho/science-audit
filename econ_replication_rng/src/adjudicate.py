"""Score masked cases without access to study metadata or the linkage key."""
from collections import Counter
from math import isclose
from pathlib import Path
import json

from frame import save

def decide(dossier):
    kind = dossier["kind"]
    evidence = dossier["evidence"]
    if dossier["linked_simulation"]:
        if dossier["linked_empirical"]:
            return "unresolved", "Conflicting source descriptions require artifact-level review."
        return "declared_simulation", "Documentation links a simulation to the specific artifact."
    if kind in ("missing_input","restricted_input"):
        if dossier["linked_access"]:
            return "documented_access_dependency", "Documentation names the input and its access condition."
        if kind == "restricted_input":
            return "repository_restriction", "The repository marks the named input restricted."
        return "unresolved", "A literal reference alone cannot establish that a required input is missing."
    if kind == "duplicate":
        for transform in dossier["linked_derivation"]:
            if isclose(transform["slope"],evidence["slope"],rel_tol=1e-6,abs_tol=1e-9) and isclose(
                    transform["offset"],evidence["offset"],rel_tol=1e-6,abs_tol=1e-8):
                return "documented_derivation", "The source assignment and exported artifact agree with the observed transform."
        return "unresolved", "The numeric match does not establish that the columns purport to measure distinct quantities."
    if kind == "rng":
        return "unresolved", "The sequence requires attribution to the documented processing steps and empirical input."
    return "unresolved", "The printed row requires confirmation of statistic labels, source and sample."

def review(src, dst):
    cases = json.loads(Path(src).read_text())
    decisions = []
    for case in cases:
        status, reason = decide(case)
        decisions.append({"blind":case["blind"],"kind":case["kind"],"status":status,"reason":reason})
    if len({r["blind"] for r in decisions}) != len(decisions):
        raise ValueError("nonunique masked cases")
    save(dst,decisions)
    print(dict(Counter(d["status"] for d in decisions)))

if __name__ == "__main__":
    review("private/dossiers_blind.json","private/adjudication.json")

"""Offline consistency checks on the released aggregates. Run with python3 verify.py."""
import json
from pathlib import Path
from hashlib import sha256

def load(name):
    return json.loads(Path(name).read_text())

def check(test):
    if not test:
        raise ValueError("Aggregate check failed")

s = load("results/summary.json")
p = load("results/privacy_scan.json")
check(p["pass"] and p["total_hits"] == 0 and p["positive_controls_pass"])
check(all(not row["hits_by_rule"] for row in p["scanned"]))
check(sha256(Path("PROTOCOL_FROZEN.md").read_bytes()).hexdigest() ==
      load("FREEZE_MANIFEST.json")["sha256"]["PROTOCOL_FROZEN.md"])
check(s["eligible_packages"] == s["screening_outcomes"]["eligible"] == 200)
check(sum(s["screening_outcomes"].values()) == s["deposits_screened"] == 397)
r = s["package_screen_flag_rates"]["rng"]
check(r["packages_with_flag"] == s["rng_matched_windows"] == 0)
check(r["packages_evaluated"] == 105 and s["counts"]["rng_windows"] == 2882658)
check(abs(r["clopper_pearson_95"][1] - (1 - 0.025 ** (1/105))) < 1e-9)
controls = load("results/rng_controls.json")
check(controls == s["rng_controls"] and controls["pass"])
check(controls["recovered"] == controls["positive_controls"] == 10)
check(controls["false_positive_windows"] == 0 and controls["negative_windows"] == 2305)
for key, count in s["candidate_decisions"].items():
    check(sum(x.get(key, 0) for x in s["candidate_decisions_by_check"].values()) == count)
check(s["candidate_decisions"]["unresolved"] == 1726)
check(sum(s["candidate_decisions"].values()) == 1742)
check(s["underlying_discrepancy_prevalence"] is None)
print("PASS | 200 eligible | 0/105 RNG | 1726 unresolved across other checks")

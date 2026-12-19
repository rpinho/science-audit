"""Independent aggregate verification. It does not import analysis modules."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import math
import re

from scipy.optimize import brentq
from scipy.stats import binom

def load(p):
    return json.loads(Path(p).read_text())

def require(condition, label):
    if not condition:
        raise AssertionError(label)

def independently_invert(observed,n):
    # Invert the binomial tail and the standardized score statistic using roots.
    z = 1.959963984540054
    p = observed/n
    lower_binom = 0.0 if not observed else brentq(lambda x:binom.sf(observed-1,n,x)-.025,0,1,xtol=1e-14)
    upper_binom = 1.0 if observed == n else brentq(lambda x:binom.cdf(observed,n,x)-.025,0,1,xtol=1e-14)
    score = lambda x:(observed-n*x)**2-z*z*n*x*(1-x)
    lower_score = 0.0 if not observed else brentq(score,0,min(p,1-1e-12),xtol=1e-14)
    upper_score = 1.0 if observed == n else brentq(score,max(p,1e-12),1,xtol=1e-14)
    return (lower_score,upper_score),(lower_binom,upper_binom)

def verify_blind_dispositions(dossiers, decisions):
    keyed = {packet["blind"]:packet for packet in dossiers}
    permitted = {"declared_simulation","documented_access_dependency","documented_derivation",
                 "repository_restriction","unresolved"}
    sensitive = re.compile(r"\b10\.\d{4,9}/|https?://|\b[\w.+-]+@[\w.-]+\.\w+\b", re.I)
    for decision in decisions:
        packet = keyed[decision["blind"]]
        status = decision["status"]
        require(packet["kind"]==decision["kind"] and status in permitted,"valid masked case decision")
        require(bool(decision["reason"]) and not {"rank","pid","author","doi","journal","filename"} & packet.keys(),
                "blind dossier fields")
        require(not sensitive.search(json.dumps(packet)),"masked dossier reference")
        if status == "declared_simulation":
            require(packet["linked_simulation"] and not packet["linked_empirical"],"simulation evidence gate")
        elif status == "documented_access_dependency":
            require(packet["kind"].endswith("_input") and packet["linked_access"],"access evidence gate")
        elif status == "repository_restriction":
            require(packet["kind"]=="restricted_input","repository restriction evidence gate")
        elif status == "documented_derivation":
            e = packet["evidence"]
            require(packet["kind"]=="duplicate" and any(
                abs(candidate["slope"]-e["slope"]) <= max(1e-9,abs(candidate["slope"])*1e-6,abs(e["slope"])*1e-6)
                and abs(candidate["offset"]-e["offset"]) <= max(1e-8,abs(candidate["offset"])*1e-6,abs(e["offset"])*1e-6)
                for candidate in packet["linked_derivation"]), "affine evidence gate")

if __name__ == "__main__":
    s = load("results/summary.json")
    m = load("FREEZE_MANIFEST.json")
    blind = load("private/dossiers_blind.json")
    decisions = load("private/adjudication.json")
    selection = load("private/selection.json")
    inputs = load("private/frame.json")
    key = load("private/dossier_key.json")
    for path,expected in m["sha256"].items():
        require(sha256(Path(path).read_bytes()).hexdigest()==expected,"freeze digest")
    require(len(inputs)==s["frame_count"] and len({r["global_id"].casefold() for r in inputs})==len(inputs),"frame size and deduplication")
    ranks = [sha256(f'20261217\n{r["global_id"].lower()}'.encode()).digest() for r in inputs]
    require(ranks==sorted(ranks),"frozen ranking")
    accepted = set(selection["selected"])
    screened = selection["screened"]
    require(screened==list(range(len(screened))),"screened rank prefix")
    require(len(accepted)==s["eligible_packages"] and accepted<=set(screened),"sample size and containment")
    require({d["blind"] for d in blind}=={d["blind"] for d in decisions}==set(key),"all candidate decisions reconciled")
    require(len(blind)==len(decisions)==len(key),"unique candidate decisions")
    verify_blind_dispositions(blind,decisions)
    methods = {"rng":"rng_windows","duplicate":"compared_pairs","summary_feasibility":"summary_rows",
               "summary_link":"linked_summary_rows","artifact":"code_files"}
    eligible = {metric:set() for metric in methods}
    screening = Counter()
    for rank in screened:
        x = load(f"private/deposits/{rank:05d}/evidence.json")
        screening[x["status"]] += 1
        require((rank in accepted)==(x["eligible"] and x["status"]=="eligible"),"cached eligibility")
        if rank in accepted:
            for metric,counter in methods.items():
                if x["counts"].get(counter,0)>0:
                    eligible[metric].add(rank)
    require(dict(screening)==s["screening_outcomes"],"screening tallies")
    flags = {metric:set() for metric in methods}
    disposition = Counter()
    for d in decisions:
        kind = d["kind"]
        if kind.endswith("_input"):
            kind = "artifact"
        flags[kind].add(key[d["blind"]]["rank"])
        disposition[d["status"]] += 1
    require(dict(disposition)==s["candidate_decisions"],"disposition tallies")
    for metric,row in s["package_screen_flag_rates"].items():
        k,n = len(flags[metric]),len(eligible[metric])
        require(flags[metric]<=eligible[metric],"flag must be evaluable")
        require((k,n)==(row["packages_with_flag"],row["packages_evaluated"]),"recounted package-level tally")
        if not n:
            require(all(row[field] is None for field in ("proportion","wilson_95","clopper_pearson_95")),"zero-denominator policy")
            continue
        require(math.isclose(row["proportion"], k/n),"exact proportion")
        for field,expected in zip(("wilson_95","clopper_pearson_95"),independently_invert(k,n)):
            require(all(abs(x-y)<2e-11 for x,y in zip(row[field],expected)),field)
    rng_cases = load("private/rng_cases.json")
    hit_count = 0
    valid_seeds = set(range(1,101)) | {1234,12345,123456789} | set(range(2020,2027))
    require({int(rank) for rank in rng_cases}==flags["rng"],"RNG flagged package count")
    for cases in rng_cases.values():
        for case in cases:
            for witness in case["hits"]:
                hit_count += 1
                require(witness["row"]>=0 and 0<=witness["offset"]<5_000_000,"RNG witness bounds")
                require((witness["engine"]=="r_mt" and witness["seed"]==1) or
                        (witness["engine"] in ("kiss32","mt64") and witness["seed"] in valid_seeds),
                        "RNG witness generator and seed")
    require(hit_count==s["rng_matched_windows"],"archived RNG match count")
    ctr = s["rng_controls"]
    require(ctr["pass"] and ctr["recovered"]==ctr["positive_controls"] and ctr["negative_windows"]>0
            and ctr["false_positive_windows"]==0 and all(ctr["stata_published_prefix_checks"]),"control results")
    require(s["underlying_discrepancy_prevalence"] is None and s["confirmed_unexplained_discrepancies"] is None,
            "prevalence interpretation")
    print(json.dumps({"independent_aggregate_checks":"pass","blinded_candidate_records_reconciled":len(blind),
                      "frozen_sample_minimum_met":len(accepted)>=150,
                      "masked_decision_gates":"pass",
                      "unresolved_records":disposition["unresolved"]}))

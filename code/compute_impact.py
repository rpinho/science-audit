"""Conclusion-Impact Pyramid: counts, two-phase Horvitz-Thompson prevalence per tier, CIs, rater agreement.

Read-only on the frozen v2 study. Reuses its wilson_ci / clopper_pearson_ci / _ht_estimate_and_var /
joint_two_phase_bootstrap verbatim (imported from the frozen module, sha256 recorded in the output), so a
tier's prevalence is computed exactly the way the v2 headline KPI was.

Usage: python3 -I code/compute_impact.py <v2_study_dir> <this_study_dir>
Writes <this_study_dir>/results/summary.json (aggregate only: no paper identifiers).
"""
import hashlib
import importlib.util
import json
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np

V2 = Path(sys.argv[1]).resolve()
HERE = Path(sys.argv[2]).resolve()
KPI_PY = V2 / "code" / "compute_single_kpi_v2.py"
spec = importlib.util.spec_from_file_location("kpi_v2", KPI_PY)
kpi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kpi)

TIERS = ("TIER_1_COSMETIC_OR_DISPLAY", "TIER_2_SECONDARY_RESULT_AFFECTED",
         "TIER_3_PRIMARY_CONCLUSION_OR_DIRECTION_AFFECTED", "TIER_U_UNASSESSABLE")
SHORT = {TIERS[0]: "T1", TIERS[1]: "T2", TIERS[2]: "T3", TIERS[3]: "TU"}
STRATA = kpi.STRATA_ORDER
FLAGGED = set(kpi.FLAGGED_STRATA)
SEED = 20261217
NBOOT = 20000


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


adj = json.loads((V2 / "private/adjudications_v2.json").read_text())
keymap = {x["packet_id"]: x for x in json.loads((V2 / "private/audit_packets_v2/packet_key_map_PRIVATE.json").read_text())}
plan = json.loads((V2 / "private/phase2_sampling_plan_v2.json").read_text())
v2sum = json.loads((V2 / "results/summary.json").read_text())
strata_N = plan["strata_N"]
N_scan = sum(strata_N.values())
assert N_scan == 994

per_paper = {r["packet_id"]: r for r in json.loads((HERE / "private/impact_per_paper.json").read_text())}


def verdict(a):
    return a["e2_paper_scanner_verdict"] if keymap[a["packet_id"]]["is_flagged"] else a["unflagged_skim_verdict"]


confirmed = [a["packet_id"] for a in adj if verdict(a) == "CONFIRMED_DISCREPANCY"]
assert len(confirmed) == 82 and set(confirmed) == set(per_paper), "tier table must cover exactly the 82 confirmed papers"


def outcomes(label_fn):
    """Per-stratum 0/1 outcome lists over ALL 511 audited packets (same construction as v2 KPI)."""
    out = {h: [] for h in STRATA}
    for a in adj:
        pid = a["packet_id"]
        h = keymap[pid]["stratum"]
        out[h].append(1 if (verdict(a) == "CONFIRMED_DISCREPANCY" and label_fn(pid)) else 0)
    return out


def prevalence(label_fn):
    ys = outcomes(label_fn)
    p, se, nhat = kpi._ht_estimate_and_var(strata_N, ys)
    _, wlo, whi = kpi.wilson_ci(nhat, N_scan)
    k_eq = int(round(nhat))
    _, clo, chi = kpi.clopper_pearson_ci(k_eq, N_scan)
    boot = kpi.joint_two_phase_bootstrap(strata_N, ys, n_boot=NBOOT, seed=SEED)
    by_h = {h: sum(ys[h]) for h in STRATA}
    return {
        "k_by_stratum": by_h,
        "n_hat": round(nhat, 4),
        "k_direct_equiv": k_eq,
        "point_estimate": round(p, 6),
        "point_estimate_pct": round(100 * p, 2),
        "ht_stratified_se": round(se, 6),
        "wilson_95ci": [round(wlo, 6), round(whi, 6)],
        "clopper_pearson_95ci": [round(clo, 6), round(chi, 6)],
        "joint_bootstrap_95ci": boot["ci95_percentile"],
        "zero_count_unflagged_strata": [h for h in STRATA if h not in FLAGGED and by_h[h] == 0],
    }


def joint_multinomial_bootstrap(label_of):
    """Same two-phase scheme as v2 joint_two_phase_bootstrap, but draws all tier categories jointly
    (multinomial within stratum) so shares of confirmed papers (ratios) get a coherent CI."""
    rng = np.random.default_rng(SEED)
    cats = list(TIERS) + ["NOT_CONFIRMED"]
    probs = np.array([strata_N[h] / N_scan for h in STRATA])
    p1 = rng.multinomial(N_scan, probs, size=NBOOT)
    tot = np.zeros((NBOOT, len(cats)))
    for i, h in enumerate(STRATA):
        pids = [a["packet_id"] for a in adj if keymap[a["packet_id"]]["stratum"] == h]
        lab = [label_of[p] if p in label_of else "NOT_CONFIRMED" for p in pids]
        n_h = len(lab)
        q = np.array([lab.count(c) / n_h for c in cats])
        if n_h == strata_N[h]:
            draws = np.array([rng.multinomial(m, q) for m in p1[:, i]]) / np.maximum(1, p1[:, i])[:, None]
        else:
            draws = rng.multinomial(n_h, q, size=NBOOT) / n_h
        tot += (p1[:, i] / N_scan)[:, None] * draws
    conf = tot[:, :4].sum(1)
    res = {}
    for j, c in enumerate(TIERS):
        share = tot[:, j] / conf
        lo, hi = np.percentile(share, [2.5, 97.5])
        res[SHORT[c]] = [round(float(lo), 6), round(float(hi), 6)]
    return res


def kappa(a, b, cats, weights=None):
    n = len(a)
    idx = {c: i for i, c in enumerate(cats)}
    M = np.zeros((len(cats), len(cats)))
    for x, y in zip(a, b):
        M[idx[x], idx[y]] += 1
    M /= n
    r, c = M.sum(1), M.sum(0)
    if weights is None:
        W = 1 - np.eye(len(cats))
    else:
        W = weights
    po = 1 - (W * M).sum()
    pe = 1 - (W * np.outer(r, c)).sum()
    return round(float((po - pe) / (1 - pe)), 4) if pe < 1 else None, round(float((M * (W == 0)).sum()), 4)


# ---------- final (adjudicated) labels ----------
final = {p: per_paper[p]["final_tier"] for p in confirmed}
flag_of = {p: keymap[p]["is_flagged"] for p in confirmed}


def counts(subset):
    c = Counter(final[p] for p in subset)
    n = len(subset)
    return {SHORT[t]: {"k": c.get(t, 0), "share": round(c.get(t, 0) / n, 4),
                       "wilson_95ci": [round(x, 4) for x in kpi.wilson_ci(c.get(t, 0), n)[1:]]} for t in TIERS} | {"n": n}


raw = {
    "all_confirmed": counts(confirmed),
    "flagged_E2": counts([p for p in confirmed if flag_of[p]]),
    "unflagged_skim": counts([p for p in confirmed if not flag_of[p]]),
}

prev = {SHORT[t]: prevalence(lambda p, t=t: final[p] == t) for t in TIERS}
prev_conf = prevalence(lambda p: True)
assert abs(prev_conf["point_estimate"] - v2sum["single_headline_kpi"]["point_estimate"]) < 1e-6, "must reproduce v2 KPI"
assert prev_conf["joint_bootstrap_95ci"] == v2sum["single_headline_kpi"]["joint_bootstrap_95ci"], "must reproduce v2 bootstrap"

share_ci = joint_multinomial_bootstrap(final)
ht_shares = {k: {"ht_share_of_confirmed": round(prev[k]["n_hat"] / prev_conf["n_hat"], 4),
                 "joint_bootstrap_95ci": share_ci[k]} for k in prev}

# ---------- sensitivity ----------
sens = {}
sens["T3_plus_TU_upper"] = prevalence(lambda p: final[p] in (TIERS[2], TIERS[3]))
sens["T2_plus_T3_substantive"] = prevalence(lambda p: final[p] in (TIERS[1], TIERS[2]))
for rater in ("raterA", "raterB"):
    sens[f"T3_{rater}_labels"] = prevalence(lambda p, r=rater: per_paper[p][f"{r}_tier"] == TIERS[2])
sens["T3_either_rater"] = prevalence(lambda p: TIERS[2] in (per_paper[p]["raterA_tier"], per_paper[p]["raterB_tier"]))
sens["T3_both_raters"] = prevalence(lambda p: per_paper[p]["raterA_tier"] == TIERS[2] and per_paper[p]["raterB_tier"] == TIERS[2])
sens["T3_high_confidence_final_only"] = prevalence(lambda p: final[p] == TIERS[2] and per_paper[p].get("final_confidence") == "HIGH")
sens["T3_incl_unresolved_as_T3_upper"] = None  # filled below
# upper bound: also count the 3 UNRESOLVED flagged papers as Tier 3
ys = outcomes(lambda p: final[p] == TIERS[2])
for a in adj:
    if verdict(a) == "UNRESOLVED":
        h = keymap[a["packet_id"]]["stratum"]
        i = [x["packet_id"] for x in adj if keymap[x["packet_id"]]["stratum"] == h].index(a["packet_id"])
        ys[h][i] = 1
p_u, se_u, nhat_u = kpi._ht_estimate_and_var(strata_N, ys)
sens["T3_incl_unresolved_as_T3_upper"] = {
    "n_hat": round(nhat_u, 4), "point_estimate": round(p_u, 6),
    "wilson_95ci": [round(x, 6) for x in kpi.wilson_ci(nhat_u, N_scan)[1:]],
    "joint_bootstrap_95ci": kpi.joint_two_phase_bootstrap(strata_N, ys, n_boot=NBOOT, seed=SEED)["ci95_percentile"]}

# ---------- agreement ----------
A = [per_paper[p]["raterA_tier"] for p in confirmed]
B = [per_paper[p]["raterB_tier"] for p in confirmed]
k_unw, po = kappa(A, B, list(TIERS))
ordinal = [i for i, p in enumerate(confirmed) if A[i] != TIERS[3] and B[i] != TIERS[3]]
oc = list(TIERS[:3])
Wq = np.array([[((i - j) / 2) ** 2 for j in range(3)] for i in range(3)])
k_w, po_o = kappa([A[i] for i in ordinal], [B[i] for i in ordinal], oc, Wq)
conf_mat = Counter((SHORT[a], SHORT[b]) for a, b in zip(A, B))
final_vs = {"final_eq_A": sum(final[p] == per_paper[p]["raterA_tier"] for p in confirmed),
            "final_eq_B": sum(final[p] == per_paper[p]["raterB_tier"] for p in confirmed),
            "A_eq_B": sum(a == b for a, b in zip(A, B)),
            "adjudicated_disagreements": sum(a != b for a, b in zip(A, B))}

# ---------- descriptive cross-tabs (no identifiers) ----------
xt_locus = Counter((per_paper[p]["final_locus"], SHORT[final[p]]) for p in confirmed)
xt_err = Counter((per_paper[p]["final_error_class"], SHORT[final[p]]) for p in confirmed)
xt_effect = Counter((per_paper[p]["final_claim_effect"], SHORT[final[p]]) for p in confirmed)
xt_stratum = Counter((keymap[p]["stratum"], SHORT[final[p]]) for p in confirmed)


def tab(c):
    rows = sorted({k[0] for k in c})
    return {r: {s: c.get((r, s), 0) for s in ("T1", "T2", "T3", "TU")} for r in rows}


pa = v2sum["phase2_audit"]
e2 = pa["E2_flagged_paper_level"]
n_flag = v2sum["raw_scanner_alerts"]["papers_flagged_raw"]
t3 = prev["T3"]
pyramid = {
    "L1_raw_automated_flag_rate": {"value": v2sum["raw_scanner_alerts"]["raw_paper_alert_rate"], "k": n_flag, "N": N_scan,
                                   "wilson_95ci": v2sum["raw_scanner_alerts"]["raw_paper_wilson_95ci"]},
    "L2_flagged_papers_benign_or_explained": {"value": round(e2["benign"] / n_flag, 6), "k": e2["benign"], "n": n_flag,
                                              "wilson_95ci": [round(x, 6) for x in kpi.wilson_ci(e2["benign"], n_flag)[1:]],
                                              "not_confirmed_incl_unresolved": round((e2["benign"] + e2["unresolved"]) / n_flag, 6)},
    "L3_verified_mismatch_prevalence_HT": {"value": v2sum["single_headline_kpi"]["point_estimate"],
                                           "joint_bootstrap_95ci": v2sum["single_headline_kpi"]["joint_bootstrap_95ci"]},
    "L4_tier3_prevalence_HT": {"value": t3["point_estimate"], "wilson_95ci": t3["wilson_95ci"],
                               "joint_bootstrap_95ci": t3["joint_bootstrap_95ci"],
                               "share_of_verified": ht_shares["T3"]},
}

summary = {
    "study_id": "census_v2_conclusion_impact",
    "parent_study": "census_v2_single_kpi_2026 (frozen; read-only)",
    "inputs_sha256": {
        "adjudications_v2.json": sha(V2 / "private/adjudications_v2.json"),
        "results/summary.json": sha(V2 / "results/summary.json"),
        "compute_single_kpi_v2.py": sha(KPI_PY),
        "RUBRIC.md": sha(HERE / "RUBRIC.md"),
        "impact_per_paper.json(private)": sha(HERE / "private/impact_per_paper.json"),
    },
    "N_scan": N_scan,
    "n_confirmed_papers": 82,
    "n_confirmed_flagged_E2": sum(flag_of.values()),
    "n_confirmed_unflagged": 82 - sum(flag_of.values()),
    "estimator": "Two-phase stratified Horvitz-Thompson over 6 strata (4 flagged strata audited 100%, 2 unflagged strata sampled 100/479 and 100/204); outcome = paper confirmed AND final tier == T; CIs: Wilson on HT-effective count, Clopper-Pearson on rounded count, joint two-phase bootstrap (B=20000, seed 20261217) — all identical to the v2 KPI code.",
    "raw_counts": raw,
    "ht_prevalence_by_tier": prev,
    "ht_prevalence_all_confirmed_reproduced": prev_conf,
    "ht_share_of_confirmed_by_tier": ht_shares,
    "sensitivity": sens,
    "rater_agreement": {
        "n": 82, "raw_agreement": po, "cohen_kappa_unweighted_4cat": k_unw,
        "n_ordinal_pairs_excl_U": len(ordinal), "quadratic_weighted_kappa_T1_T2_T3": k_w,
        "confusion_raterA_x_raterB": {f"{a}|{b}": v for (a, b), v in sorted(conf_mat.items())},
        **final_vs},
    "crosstab_locus_x_tier": tab(xt_locus),
    "crosstab_error_class_x_tier": tab(xt_err),
    "crosstab_claim_effect_x_tier": tab(xt_effect),
    "crosstab_stratum_x_tier": tab(xt_stratum),
    "pyramid": pyramid,
}
out = HERE / "results/summary.json"
out.write_text(json.dumps(summary, indent=2))
print(json.dumps({"raw": {k: {t: v[t]["k"] for t in ("T1", "T2", "T3", "TU")} for k, v in raw.items()},
                  "prev": {k: [v["point_estimate_pct"], v["wilson_95ci"], v["joint_bootstrap_95ci"]] for k, v in prev.items()},
                  "agreement": summary["rater_agreement"]}, indent=1))

#!/usr/bin/env python3
"""Reproduce the four-brand openFDA FAERS comparison. Requires SciPy."""

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
from statistics import NormalDist
import time
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen

from scipy import __version__ as scipy_version
from scipy.stats import chi2, fisher_exact

BRANDS = {
    "mounjaro_brand": ("Mounjaro", 2022), "zepbound_brand": ("Zepbound", 2023),
    "ozempic_brand": ("Ozempic", 2017), "wegovy_brand": ("Wegovy", 2021),
}
PAIRS = {
    "pooled": (("mounjaro_brand", "zepbound_brand"), ("ozempic_brand", "wegovy_brand")),
    "weight_loss": (("zepbound_brand",), ("wegovy_brand",)),
    "diabetes": (("mounjaro_brand",), ("ozempic_brand",)),
}
SIGNALS = {
    "accidental_overdose": ("Accidental overdose", ["Accidental overdose"]),
    "overdose": ("Overdose", ["Overdose"]),
    "incorrect_dose": ("Incorrect dose administered", ["Incorrect dose administered"]),
    "underdose": ("Underdose", ["Underdose"]),
    "product_quality": ("Product quality issue", ["Product quality issue"]),
    "pancreatitis": ("Pancreatitis composite", ["Pancreatitis", "Pancreatitis acute"]),
    "gastroparesis": ("Gastroparesis / impaired gastric emptying",
                      ["Gastroparesis", "Impaired gastric emptying"]),
    "suicidal_ideation": ("Suicidal ideation", ["Suicidal ideation"]),
    "tachycardia_hr": ("Heart rate / tachycardia / palpitations",
                      ["Heart rate increased", "Tachycardia", "Palpitations", "Sinus tachycardia"]),
    "dysesthesia_skin": ("Sensory symptoms including allodynia",
                         ["Dysaesthesia", "Hyperaesthesia", "Allodynia", "Paraesthesia",
                          "Skin burning sensation"]),
    "naion_optic": ("Optic neuropathy / blindness composite",
                   ["Ischaemic optic neuropathy", "Optic ischaemic neuropathy",
                    "Non-arteritic anterior ischaemic optic neuropathy", "Blindness"]),
    "hypoglycaemia": ("Hypoglycaemia", ["Hypoglycaemia"]),
    "vomiting": ("Vomiting", ["Vomiting"]),
    "dehydration_aki": ("Dehydration / acute kidney injury", ["Dehydration", "Acute kidney injury"]),
}
Z = NormalDist().inv_cdf(0.975)
GATE = (
    ("all_reports", "weight_loss"), ("all_reports", "diabetes"),
    ("serious_only", "pooled"), ("serious_only", "weight_loss"), ("serious_only", "diabetes"),
)
FDA_API = "https://api.fda.gov/drug/event.json"


def query_plan():
    """Replicate the source harvester's report-level predicates."""
    plan = {}
    for brand, (name, _) in BRANDS.items():
        cohort = f'patient.drug.drugcharacterization:1 AND patient.drug.medicinalproduct:"{name.upper()}"'
        queries = {"total": cohort, "serious": f"({cohort}) AND serious:1",
                   "signals": {}, "signals_serious": {}}
        for key, (_, terms) in SIGNALS.items():
            pt = " OR ".join(f'"{term}"' for term in terms)
            event = f"({cohort}) AND patient.reaction.reactionmeddrapt.exact:({pt})"
            queries["signals"][key] = event
            queries["signals_serious"][key] = f"{event} AND serious:1"
        plan[brand] = queries
    return plan


def fetch_live(plan):
    """Collect fresh margins and intersections together from one index update."""
    index_dates = set()

    def fetch(search, **parameters):
        params = dict(search=search, **parameters)
        if api_key := os.environ.get("OPENFDA_API_KEY"):
            params["api_key"] = api_key
        time.sleep(0.3)
        try:
            with urlopen(f"{FDA_API}?{urlencode(params)}", timeout=30) as response:
                result = json.load(response)
        except HTTPError as error:
            if error.code == 404 and json.load(error).get("error", {}).get("code") == "NOT_FOUND":
                return None
            raise RuntimeError(f"openFDA returned HTTP {error.code} for {search}") from None
        except OSError as error:
            raise RuntimeError(f"openFDA request failed for {search}: {error}") from None
        index_dates.add(result["meta"]["last_updated"])
        if len(index_dates) != 1:
            raise RuntimeError("openFDA index changed during collection. Retry the complete extraction.")
        return result

    def total(search):
        result = fetch(search, limit=1)
        return 0 if result is None else result["meta"]["results"]["total"]

    cohorts = {}
    for brand, queries in plan.items():
        print(f"Collecting openFDA counts for {BRANDS[brand][0]}", flush=True)
        cohort = {kind: total(queries[kind]) for kind in ("total", "serious")}
        for kind in ("signals", "signals_serious"):
            cohort[kind] = {key: total(query) for key, query in queries[kind].items()}
        dates = fetch(queries["total"], count="receivedate")
        years = {}
        for entry in (dates or {}).get("results", []):
            year = str(entry["time"])[:4]
            years[year] = years.get(year, 0) + entry["count"]
        cohort["by_year"] = dict(sorted(years.items()))
        cohorts[brand] = cohort
    return {"cohorts": cohorts}, {
        "mode": "live_openFDA", "index_last_updated": next(iter(index_dates)),
    }


def validate_count(value, lower, upper, field):
    if type(value) is not int or not lower <= value <= upper:
        raise ValueError(f"{field} must be an integer in [{lower}, {upper}].")


def intersection_bounds(total, event, subset):
    return max(0, event - (total - subset)), min(event, subset)


def read_cohorts(data):
    cohorts = {}
    for brand, (name, approval_year) in BRANDS.items():
        record = data["cohorts"][brand]
        n, serious = record["total"], record["serious"]
        validate_count(n, 1, math.inf, f"{name} total")
        validate_count(serious, 0, n, f"{name} serious")
        joint = record.get("signals_serious", {})
        counts = {}
        for key in SIGNALS:
            a = record["signals"][key]
            validate_count(a, 0, n, f"{name} {key}")
            lower, upper = intersection_bounds(n, a, serious)
            x = joint.get(key)
            if x is not None:
                validate_count(x, lower, upper, f"{name} serious {key}")
            counts[key] = {"all": a, "serious": x, "serious_count_bounds": [lower, upper]}
        years = record.get("by_year", {})
        for year, count in years.items():
            if len(year) != 4 or not year.isascii() or not year.isdigit():
                raise ValueError(f"Invalid first-receipt year for {name}: {year}")
            validate_count(count, 0, n, f"{name} year {year}")
        validate_count(sum(years.values()), 0, n, f"{name} annual count sum")
        cohorts[brand] = {
            "name": name, "initial_us_approval_year": approval_year,
            "total": n, "serious": serious, "serious_fraction": serious / n,
            "by_first_receipt_year": dict(sorted(years.items())),
            "unallocated_first_receipt_year": n - sum(years.values()),
            "count_before_us_approval_year": sum(c for y, c in years.items() if int(y) < approval_year),
            "signal_counts": counts, "top_30_reactions": record.get("top_30_reactions", []),
        }
    return cohorts


def direction(signed_value):
    if signed_value == 0:
        return "equal"
    return "higher_tirzepatide" if signed_value > 0 else "lower_tirzepatide"


def ratio(numerator, denominator):
    if denominator:
        return numerator / denominator
    return "infinity" if numerator else None


def table_stats(a, c, nt, ns):
    b, d = nt - a, ns - c
    table = [[a, b], [c, d]]
    defined = 0 < a + c < nt + ns
    result = {
        "status": "estimated" if defined else "degenerate_event_margin",
        "table": table, "tirzepatide_reporting_fraction": a / nt,
        "semaglutide_reporting_fraction": c / ns,
        "point_direction": direction(a * ns - c * nt) if defined else None,
        "ror": None, "woolf_95_ci": None, "woolf_log_variance": None,
        "zero_cell_correction": None, "fisher_p_two_sided": None,
        "pearson_chi_square": None, "pearson_p": None, "min_expected_cell": None,
    }
    if defined:
        correction = 0.0 if min(a, b, c, d) else 0.5
        aw, bw, cw, dw = (x + correction for x in (a, b, c, d))
        ror = aw * dw / (bw * cw)
        variance = sum(1 / x for x in (aw, bw, cw, dw))
        width = Z * math.sqrt(variance)
        pooled_fraction = (a + c) / (nt + ns)
        statistic = (nt * ns / (nt + ns) * (a / nt - c / ns) ** 2
                     / (pooled_fraction * (1 - pooled_fraction)))
        result.update(
            ror=ror, woolf_95_ci=[ror * math.exp(-width), ror * math.exp(width)],
            woolf_log_variance=variance, zero_cell_correction=correction,
            fisher_p_two_sided=float(fisher_exact(table).pvalue),
            pearson_chi_square=statistic, pearson_p=float(chi2.sf(statistic, 1)),
            min_expected_cell=min(nt, ns) * min(pooled_fraction, 1 - pooled_fraction),
        )
    return result


def bounded_ror(t_bounds, s_bounds, nt, ns):
    """Sharp bounds on the uncorrected ROR over feasible integer event counts."""
    a_lo, a_hi = t_bounds
    c_lo, c_hi = s_bounds
    low = ratio(a_lo * (ns - c_hi), (nt - a_lo) * c_hi)
    high = ratio(a_hi * (ns - c_lo), (nt - a_hi) * c_lo)
    # Undefined corners occur only when every report or no report has the event.
    # If just one corner is undefined, every defined ROR is at the other limit.
    if low is None:
        low = high
    if high is None:
        high = low
    return {"tirzepatide_event_bounds": list(t_bounds), "semaglutide_event_bounds": list(s_bounds),
            "ror_bounds": [low, high],
            "can_be_below_one": a_lo * ns < c_hi * nt,
            "can_be_above_one": a_hi * ns > c_lo * nt}


def comparison(cohorts, groups, signal, serious_only):
    sizes, counts, bounds = [], [], []
    for brands in groups:
        records = [cohorts[k] for k in brands]
        sizes.append(sum(r["serious" if serious_only else "total"] for r in records))
        values = [r["signal_counts"][signal] for r in records]
        if serious_only:
            ranges = [(v["serious"], v["serious"]) if v["serious"] is not None
                      else v["serious_count_bounds"] for v in values]
            low, high = (sum(edge) for edge in zip(*ranges))
            bounds.append((low, high))
            counts.append(low if low == high else None)
        else:
            counts.append(sum(v["all"] for v in values))
    if not all(sizes) or None in counts:
        result = {"status": "empty_cohort" if not all(sizes) else "missing_joint_counts",
                  "table": None, "ror": None, "woolf_95_ci": None,
                  "fisher_p_two_sided": None, "pearson_p": None}
        if all(sizes):
            result["identification"] = bounded_ror(*bounds, *sizes)
        return result
    return table_stats(*counts, *sizes)


def stratification(tables):
    pooled, weight, diabetes = (tables[k] for k in PAIRS)
    if any(t["status"] != "estimated" for t in (pooled, weight, diabetes)):
        return {"status": "unavailable", "strict_simpson_reversal": None}
    p, w, d = (t["point_direction"] for t in (pooled, weight, diabetes))
    mh_num = mh_den = 0.0
    for t in (weight, diabetes):
        (a, b), (c, d_cell) = t["table"]
        n = a + b + c + d_cell
        mh_num += a * d_cell / n
        mh_den += b * c / n
    se = math.sqrt(weight["woolf_log_variance"] + diabetes["woolf_log_variance"])
    log_ratio = math.log(weight["ror"]) - math.log(diabetes["ror"])
    return {
        "status": "estimated",
        "strict_simpson_reversal": w == d and p != w and "equal" not in (p, w),
        "opposite_matched_directions": w != d and "equal" not in (w, d),
        "mantel_haenszel_ror": ratio(mh_num, mh_den),
        "weight_loss_to_diabetes_ror_ratio": math.exp(log_ratio),
        "weight_loss_to_diabetes_ror_ratio_95_ci": [
            math.exp(log_ratio - Z * se), math.exp(log_ratio + Z * se),
        ],
        "woolf_between_strata_p": math.erfc(abs(log_ratio) / (se * math.sqrt(2))),
    }


def calendar_window(cohorts, groups):
    brands = [cohorts[group[0]] for group in groups]
    start = 1 + max(c["initial_us_approval_year"] for c in brands)
    if any(c["unallocated_first_receipt_year"] for c in brands):
        return {"start_year": start, "status": "incomplete_year_margins"}
    counts = [sum(n for y, n in c["by_first_receipt_year"].items() if int(y) >= start)
              for c in brands]
    if not all(counts):
        return {"start_year": start, "status": "empty_cohort_in_window"}
    return {"start_year": start, "status": "bounded", "total_in_window": counts,
            "fraction_in_window": [n / c["total"] for n, c in zip(counts, brands)]}


def calendar_signal_bounds(cohorts, groups, signal, window):
    if window["status"] != "bounded":
        return {"status": window["status"]}
    brands = [cohorts[group[0]] for group in groups]
    counts = window["total_in_window"]
    limits = [intersection_bounds(c["total"], c["signal_counts"][signal]["all"], n)
              for c, n in zip(brands, counts)]
    return {"status": "bounded", **bounded_ror(*limits, *counts)}


def apply_gate(signals):
    """Intersection-union p per signal, followed by Holm across all signals."""
    eligible = []
    for key, result in signals.items():
        tests = [result[denominator][pair] for denominator, pair in GATE]
        reasons = [t["status"] for t in tests if t["status"] != "estimated"]
        gate = {"status": "not_assessable", "passes": None, "direction": None,
                "intersection_union_p": None, "holm_p": None}
        result["report_gate"] = gate
        if reasons:
            gate["unavailable_statuses"] = sorted(set(reasons))
            continue
        directions = {t["point_direction"] for t in tests}
        consistent = len(directions) == 1 and "equal" not in directions
        if consistent:
            gate["direction"] = tests[0]["point_direction"]
        gate["intersection_union_p"] = max(t["fisher_p_two_sided"] for t in tests) if consistent else 1.0
        gate["all_woolf_intervals_exclude_one_in_same_direction"] = (
            consistent and all(lo > 1 if gate["direction"] == "higher_tirzepatide" else hi < 1
                               for lo, hi in (t["woolf_95_ci"] for t in tests))
        )
        eligible.append((gate["intersection_union_p"], key))
    running = 0.0
    for rank, (p, key) in enumerate(sorted(eligible)):
        gate = signals[key]["report_gate"]
        running = max(running, min(1.0, (len(signals) - rank) * p))
        gate["holm_p"] = running
        gate["passes"] = running < 0.05 and gate["all_woolf_intervals_exclude_one_in_same_direction"]
        gate["status"] = "passes" if gate["passes"] else "fails"


def analyze(data, source, plan):
    cohorts = read_cohorts(data)
    comparisons = {
        pair: {
            "brands": {"tirzepatide": groups[0], "semaglutide": groups[1]},
            **{kind: [sum(cohorts[k][field] for k in group) for group in groups]
               for kind, field in (("all_reports", "total"), ("serious_only", "serious"))},
        } for pair, groups in PAIRS.items()
    }
    calendar = {k: calendar_window(cohorts, PAIRS[k]) for k in ("weight_loss", "diabetes")}
    results = {}
    for signal, (label, terms) in SIGNALS.items():
        result = {"label": label, "meddra_terms": terms}
        for key, serious in (("all_reports", False), ("serious_only", True)):
            result[key] = {pair: comparison(cohorts, group, signal, serious)
                           for pair, group in PAIRS.items()}
        result["brand_stratification"] = {kind: stratification(result[kind])
                                          for kind in ("all_reports", "serious_only")}
        result["common_window_bounds"] = {
            pair: calendar_signal_bounds(cohorts, PAIRS[pair], signal, window)
            for pair, window in calendar.items()
        }
        result["serious_vs_all_direction_change"] = {
            pair: (
                result["serious_only"][pair]["point_direction"]
                != result["all_reports"][pair]["point_direction"]
                if all(result[k][pair]["status"] == "estimated" for k in ("all_reports", "serious_only"))
                else None
            ) for pair in PAIRS
        }
        results[signal] = result
    apply_gate(results)
    return {
        "schema_version": 1, "source": source, "scipy_version": scipy_version,
        "methods": {
            "orientation": "Tirzepatide versus semaglutide",
            "table": "Rows tirzepatide and semaglutide, columns signal and all other reports",
            "pooling": "Sum of brand counts, cross-brand report overlap unknown",
            "woolf": "95% log-Woolf CI, with 0.5 added to all four cells if any cell is zero and both outcome categories occur",
            "tests": "Two-sided Fisher and uncorrected Pearson chi-square with 1 df on original cells. Zero p implies floating-point underflow. Prefer Fisher when any expected cell is below 5.",
            "missing_joints": "Sharp nonprobabilistic bounds; infinity is encoded as a string",
            "report_gate": {"required_comparisons": GATE, "alpha": 0.05,
                            "rule": "Common point direction and all Woolf intervals exclude one in that direction. Holm across all 14 on maximum required two-sided Fisher p (1 if directions differ), with unassessed signals treated as 1 for adjustment."},
        },
        "cohorts": cohorts, "comparisons": comparisons, "common_calendar_windows": calendar,
        "signals": results, "openfda_query_plan": {"endpoint": FDA_API, "queries": plan},
    }


def estimate_text(test):
    lo, hi = test["woolf_95_ci"]
    return f"{test['ror']:.3g} ({lo:.3g}–{hi:.3g})"


def make_report(results):
    signals = results["signals"]
    passed = [s for s in signals.values() if s["report_gate"]["passes"]]
    unavailable = sum(s["report_gate"]["status"] == "not_assessable" for s in signals.values())
    full_bounds = sum(
        all(t.get("identification", {}).get("ror_bounds") == [0.0, "infinity"]
            for t in s["serious_only"].values())
        for s in signals.values()
    )
    lines = ["# Tirzepatide vs semaglutide in openFDA FAERS", ""]
    if unavailable == len(signals):
        estimated = sum(t["status"] == "estimated" for s in signals.values()
                        for t in s["all_reports"].values())
        lines.append(
            "**The robustness rule could not be evaluated for any signal.** "
            f"The JSON contains {estimated} estimated all-report RORs, Woolf intervals and p-values."
        )
        if full_bounds:
            lines[-1] += (" The summary gives brand-level serious totals without the number of serious "
                          "reports mentioning each signal.")
    else:
        lines.append(f"**{len(passed)} of {len(signals)} signals met the robustness rule.** "
                     f"The rule could be evaluated for {len(signals) - unavailable} signals.")
    if passed:
        lines += ["", "| Signal | All pooled | All weight loss | All diabetes | Serious pooled | Serious weight loss | Serious diabetes | Holm p |",
                  "|---|---:|---:|---:|---:|---:|---:|---:|"]
        for s in passed:
            estimates = [estimate_text(s[kind][pair]) for kind in ("all_reports", "serious_only")
                         for pair in PAIRS]
            lines.append("| " + " | ".join([s["label"], *estimates, f"{s['report_gate']['holm_p']:.3g}"]) + " |")
        lines += ["", "Cells show ROR (95% Woolf confidence interval). Values above 1 indicate higher "
                  "reporting odds for tirzepatide."]
    lines += ["", "## Denominators", "",
              "| Brand comparison | All reports, tirzepatide / semaglutide | Serious reports, tirzepatide / semaglutide |",
              "|---|---:|---:|"]
    pair_labels = ("Pooled", "Weight loss (Zepbound / Wegovy)", "Diabetes (Mounjaro / Ozempic)")
    for label, c in zip(pair_labels, results["comparisons"].values()):
        nt, ns = c["all_reports"]
        st, ss = c["serious_only"]
        lines.append(f"| {label} | {nt:,} / {ns:,} | {st:,} / {ss:,} |")
    nt, ns = results["comparisons"]["pooled"]["all_reports"]
    st, ss = results["comparisons"]["pooled"]["serious_only"]
    lines += ["", f"Serious reports make up {st / nt:.1%} of pooled tirzepatide brand matches and "
              f"{ss / ns:.1%} of pooled semaglutide brand matches. Injection-site and device complaints can change "
              "the mix of reports in either denominator. Their contribution to this difference is "
              "unquantified because the snapshot lacks their joint counts with seriousness."]
    pain = {c["name"]: next((r["count"] for r in c["top_30_reactions"]
                            if r["term"] == "INJECTION SITE PAIN"), None)
            for c in results["cohorts"].values()}
    if all(pain[k] is not None for k in ("Mounjaro", "Zepbound", "Wegovy")):
        lines[-1] += (f" For example, injection-site pain appears on {pain['Mounjaro']:,} Mounjaro, "
                      f"{pain['Zepbound']:,} Zepbound and {pain['Wegovy']:,} Wegovy reports in the top-term "
                      "summaries. Terms can co-occur on one report.")
    if full_bounds:
        lines += ["", f"For {full_bounds} signals, the observed margins allow an uncorrected serious-only "
                  "ROR from zero to infinity in all three comparisons. These limits follow from all feasible "
                  "allocations of signal reports between serious and remaining reports within each brand."]
    diagnostics = [s["brand_stratification"]["all_reports"] for s in signals.values()]
    reversals = sum(d["strict_simpson_reversal"] is True for d in diagnostics)
    opposite = sum(d.get("opposite_matched_directions") is True for d in diagnostics)
    assessed = sum(d["status"] == "estimated" for d in diagnostics)
    lines += ["", "## Indication and calendar time", "",
              f"Among {assessed} evaluable all-report signals, {reversals} showed a strict Simpson "
              f"reversal, where the pooled direction opposes both brand-pair directions. In {opposite}, "
              "the two brand pairs pointed in opposite directions. The JSON includes Mantel–Haenszel "
              "estimates and a test of between-pair heterogeneity. Brand pairs approximate the intended "
              "indication. Patient indication, formulation and dose are unavailable in the margins.", ""]
    for pair, label in zip(("weight_loss", "diabetes"), pair_labels[1:]):
        window = results["common_calendar_windows"][pair]
        if window["status"] == "bounded":
            pt, ps = window["fraction_in_window"]
            candidate_bounds = [s["common_window_bounds"][pair] for s in signals.values()]
            both = sum(b["can_be_below_one"] and b["can_be_above_one"] for b in candidate_bounds)
            lines.append(f"- {label} from {window['start_year']} onward accounts for {pt:.1%} of tirzepatide "
                         f"and {ps:.1%} of semaglutide reports in the pair. In that window, "
                         f"the year margins permit a direction either way for {both} of {len(signals)} signals.")
    lines += ["", "These windows begin in the first full calendar year after the later initial US approval "
              "in each pair. The JSON gives the ROR ranges compatible with each common-window margin. "
              "Signal-by-year counts are needed to estimate calendar-adjusted RORs. First receipt "
              "by FDA dates the report and can precede later changes to it. "
              "[US approval dates](https://www.cbo.gov/system/files/2024-10/60441-medicare-coverage-obesity.pdf) "
              "[openFDA field definitions](https://open.fda.gov/fields/drugevent_reference.pdf)",
              "", "## Methods and interpretation", "",
              "Each brand–signal count uses the union of exact MedDRA terms. The optic composite includes "
              "Blindness, and the sensory composite includes paraesthesia and several other symptoms. "
              "NAION-specific and allodynia-specific comparisons require narrower counts. Rybelsus and "
              "other cohorts are outside the requested comparisons. The source query matches the brand "
              "name and a suspect-drug code at report level. The aggregates cannot verify the named drug’s "
              "role or reaction attribution. Pooling sums brand totals. Cross-brand overlap is unknown.",
              "", "The robustness rule uses both brand pairs under both denominators and the pooled serious-only "
              "comparison. All five must point in the same direction with 95% Woolf intervals excluding 1. "
              "The largest of their two-sided Fisher p-values is adjusted by Holm across 14 signals and must "
              "be below 0.05. The JSON includes every crude comparison and uncorrected Pearson p-value. "
              "For Woolf estimates, 0.5 is added to all cells if any cell is zero and both outcome categories "
              "occur. Nominal intervals and tests assume independent observations.",
              "", "RORs measure the mix of reported reactions. Incomplete reporting, duplicate cases, "
              "reporting attention and differences in indication and case mix can affect RORs. Restricting "
              "to serious reports can itself introduce selection bias. The serious flag applies to the "
              "whole report and can reflect another reaction. FAERS lacks treated-patient denominators "
              "and cannot establish comparative incidence or causation. "
              "[FDA on interpreting FAERS](https://www.fda.gov/drugs/cder-conversations/understanding-cders-postmarket-safety-surveillance-programs-and-public-data)",
              "", "## Reproduce", ""]
    source = results["source"]
    if source["mode"] == "local_summary":
        lines.append(f"Input {source['filename']} with SHA-256 {source['sha256']}.")
    else:
        lines.append(f"Live openFDA index last updated {source['index_last_updated']}.")
    lines += ["", "`python3 analyze_tirz_vs_sema.py` with SciPy installed generates this report and "
              "`tirz_vs_sema_results.json`. A matching archived extract can supply a "
              "`signals_serious` mapping of signal keys to joint counts per brand via `--input`. "
              "With network access, `--live` collects new all-report counts, serious totals and "
              "serious-signal intersections together from openFDA. Those estimates describe the newly "
              "queried index. Use `--output-dir` to retain the original snapshot outputs when running live."]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    inputs = parser.add_mutually_exclusive_group()
    inputs.add_argument("--input", type=Path, help="Summary JSON, optionally with signals_serious per brand")
    inputs.add_argument("--live", action="store_true", help="Query all margins and serious intersections anew")
    parser.add_argument("--output-dir", type=Path, default=Path("."))
    args = parser.parse_args()
    plan = query_plan()
    try:
        if args.live:
            data, source = fetch_live(plan)
        else:
            path = args.input or Path(__file__).with_name("faers_glp1_peptides_summary.json")
            raw = path.read_bytes()
            data = json.loads(raw)
            source = {"mode": "local_summary", "filename": path.name,
                      "sha256": hashlib.sha256(raw).hexdigest()}
        results = analyze(data, source, plan)
    except (OSError, ValueError, RuntimeError, KeyError) as error:
        parser.exit(1, f"Analysis failed: {error}\n")
    report = make_report(results)
    payload = json.dumps(results, indent=2, allow_nan=False)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "tirz_vs_sema_results.json").write_text(payload + "\n", encoding="utf-8")
    (args.output_dir / "TIRZ_VS_SEMA_ROR_REPORT.md").write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()

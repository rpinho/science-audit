#!/usr/bin/env python3
"""Reproduce clinical trials Conclusion-Impact Pyramid projections and 95% intervals
from the public aggregate summary (results/rct_impact_summary.json).

Checks both the initial tier counts (68 / 20 / 3 / 1) and the blind-referee-adjusted
counts (68 / 21 / 2 / 1) reported in referee_reports/REFEREE_PYRAMID_CLAUDE.md.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy.stats import beta


def wilson(x: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    p = x / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    summary = json.loads((root / "results" / "rct_impact_summary.json").read_text())

    f_flag = summary["corpus"]["headline_flagged_papers"]
    n_check = summary["corpus"]["headline_checkable_papers"]
    n_sample = summary["validation"]["current_paper_sample"]
    n_true = summary["validation"]["validated_true"]
    fr = f_flag / n_check

    assert (f_flag, n_check, n_sample, n_true) == (4175, 15363, 118, 92)

    print(f"Clinical Trials frame: {f_flag}/{n_check} ({fr:.6%}), retained sample={n_sample}, TRUE={n_true}")
    print("\n--- Pre-referee counts (68 / 20 / 3 / 1) ---")
    tiers_orig = {"T1": 68, "T2": 20, "T3": 3, "TU": 1}
    for label, x in tiers_orig.items():
        lo, hi = wilson(x, n_sample)
        slo, shi = wilson(x, n_true)
        proj = x / n_sample * fr
        print(
            f"{label}: {x}/{n_true}={x/n_true:.2%} (Wilson {slo:.2%}-{shi:.2%})  "
            f"proj={proj:.4%}  WilsonFF={lo*fr:.2%}-{hi*fr:.2%}"
        )

    # Assert exact match against published results/rct_impact_summary.json
    t3_stored = summary["tiers"]["TIER_3_PRIMARY_ENDPOINT_OR_CONCLUSION_AFFECTED"]
    assert abs((3 / n_sample * fr) - t3_stored["projected_prevalence_among_checkable"]) < 1e-12

    print("\n--- Blind-referee-adjusted counts (68 / 21 / 2 / 1) ---")
    for label, x in [("T3=2 (referee)", 2), ("T3=3 (initial)", 3), ("T3=2 + TU=1", 3)]:
        lo, hi = wilson(x, n_sample)
        s_lo, s_hi = wilson(x, n_true)
        cp_lo = beta.ppf(0.025, x, n_sample - x + 1) * fr
        cp_hi = beta.ppf(0.975, x + 1, n_sample - x) * fr
        print(
            f"{label}: share {x}/{n_true}={x/n_true:.2%} ({s_lo:.2%}-{s_hi:.2%})  "
            f"proj={x/n_sample*fr:.3%}  WilsonFF={lo*fr:.2%}-{hi*fr:.2%}  "
            f"CP={cp_lo:.2%}-{cp_hi:.2%}  papers~{x/n_sample*f_flag:.0f}"
        )

    x_t2 = 21
    lo, hi = wilson(x_t2, n_sample)
    print(f"T2=21: share {x_t2}/{n_true}={x_t2/n_true:.2%}  proj={x_t2/n_sample*fr:.3%}  WilsonFF={lo*fr:.2%}-{hi*fr:.2%}")

    rng = np.random.default_rng(20261216)
    draws = 100000
    other_non_true = n_sample - n_true
    m = rng.multinomial(n_sample, np.array([68, 21, 2, 1, other_non_true]) / n_sample, size=draws)
    f = rng.binomial(n_check, fr, size=draws) / n_check
    for i, t in enumerate(["T1", "T2", "T3", "TU"]):
        ci = (np.percentile(m[:, i] / n_sample * f, [2.5, 97.5]) * 100).round(2)
        print(f"Bootstrap 95% (referee {t}): {ci[0]:.2f}%-{ci[1]:.2f}%")


if __name__ == "__main__":
    main()

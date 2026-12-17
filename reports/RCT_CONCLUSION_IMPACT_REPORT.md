# Conclusion-Impact Pyramid audit

Of the **92 papers with a validated TRUE headline flag**, **68** had a cosmetic or baseline discrepancy, **20** had a secondary, safety, or subgroup discrepancy, **3** had a discrepancy affecting a primary endpoint or conclusion, and **1** was unassessable. Tier 3 projects to **0.69%** of the **15,363** checkable papers (fixed-frame Wilson 95% CI **0.24%–1.96%**). In two of the three Tier 3 papers, the stated tests applied to the printed counts changed the reported significance decision at p = 0.05. The third discrepancy affected a reported measurement of the primary endpoint.

## Impact and projected prevalence

| Tier | Count | Share of TRUE (95% Wilson CI) | Tier precision | Projected prevalence | Fixed-frame Wilson 95% CI | Bootstrap 95% CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 · Cosmetic or baseline | 68 | 73.91% (64.11%–81.80%) | 57.63% | 15.66% | 13.21%–17.98% | 13.20%–18.09% |
| 2 · Secondary outcome or subgroup | 20 | 21.74% (14.54%–31.21%) | 16.95% | 4.61% | 3.06%–6.72% | 2.81%–6.51% |
| 3 · Primary endpoint or conclusion | 3 | 3.26% (1.12%–9.15%) | 2.54% | 0.69% | 0.24%–1.96% | 0.00%–1.60% |
| U · Unassessable | 1 | 1.09% (0.19%–5.90%) | 0.85% | 0.23% | 0.04%–1.26% | 0.00%–0.70% |

Tier precision uses all 118 retained sampled flags. The projection multiplies each tier's precision by the exact flag rate, **4,175/15,363 (27.175682%)**. The four projections sum to **21.19%**, matching the published precision-adjusted headline point estimate. Using all 120 original draws gives a Tier 3 projection of **0.68%**. If the unassessable TRUE flag were Tier 3, the point estimate would be **0.92%**. This sensitivity varies the disposition of that one flag.

The Wilson intervals in the share column use 92 as the denominator. For fixed-frame projected intervals, the Wilson calculation uses 118 as the denominator and scales its bounds by 4,175/15,363. The bootstrap uses 100,000 draws with seed 20261216, jointly resampling the tier counts and remaining validation outcomes from the 118 retained papers. It also independently resamples the headline flag count among 15,363 papers and takes the 2.5th and 97.5th percentiles of the product. The intervals are marginal and address sampling variability. The rare-tier percentile bootstrap can include zero when resamples omit that tier.

## Sources and adjudication

The published validation file is aggregate-only. It summarizes 540 item reviews, gives class and agreement counts and reports precision by check. The original local sample and reconciled verdicts supplied the paper mapping. The audit reproduced the published class counts for the retained validation sample and the headline, C1 and C4 paper counts from the local scored validation and extraction records. Of the 120 original paper-precision draws, 118 remained flagged in the final run. They included 92 TRUE, 15 convention, 9 extraction and 2 unclear verdicts. The two unclear validation verdicts stay in the projection denominator and have no impact tier. The 92 TRUE records include 91 C2 count/percentage checks and one C3 integer-scale mean/SD check. Each matched a unique paper and the original cached full-text XML. The two published JSON files matched their local counterparts byte for byte. [Published aggregate](https://raw.githubusercontent.com/rpinho/rct-arithmetic-consistency-audit-2026/47a7b63cc437190eb4eeeac400e02778a0a16d99/results/aggregate.json), [published validation](https://raw.githubusercontent.com/rpinho/rct-arithmetic-consistency-audit-2026/47a7b63cc437190eb4eeeac400e02778a0a16d99/results/validation.json).

The review traced each sampled cell to its table, matched the row and column in the XML, and used captions, footnotes, endpoint definitions and the results and conclusions to assign impact. A registry entry resolved endpoint status in one case. Tier 1 covers descriptive and baseline displays. Tier 2 includes reported secondary or safety comparisons, subgroup comparisons of a primary outcome, and supportive process outcomes with the overall primary result intact on the available evidence. Tier 3 applies to a directly affected primary outcome or a reproducible threshold conflict or change in the main conclusion. Tier U applies when the locator and evidence fail to establish impact. A possible denominator inferred from adjacent rows was insufficient on its own to infer a significance flip. The unassessable case had a repeated cell value across table panels and conflicting denominator evidence. A single reviewer assigned impact tiers in this follow-up.

Tier 3 includes primary endpoint reporting errors whose effect on the overall inferential decision cannot be recovered. The two reconstructed threshold conflicts apply to the tests and counts as printed. They establish internal disagreement and leave the underlying data and the correct analysis unresolved. For one tier assignment, a shared table header also covered other outcome rows. The assignment followed the validated row.

## C1 and C4 gross decision-error flags

| Published check | Flagged/checkable | Raw rate | Published bootstrap 95% CI |
| --- | ---: | ---: | ---: |
| C1 · Test statistic versus p-value | 263/2,733 | 9.623125% | 8.53%–10.76% |
| C4 · Ratio, confidence interval and p-value | 69/2,696 | 2.559347% | 1.97%–3.19% |

These are paper counts with at least one flag for a reported and recomputed p-value on opposite sides of 0.05 under the study's check rules. C1 recomputes p from the test statistic and degrees of freedom where applicable. C4 approximates p from a ratio and its confidence interval on the log scale. The original C4 seeded control recovered 92/100 errors, below the frozen 95% threshold, so its rate is descriptive. Endpoint relevance and decision-specific precision were outside these aggregate results. The C1 and C4 denominators are check-specific and can overlap each other and the headline frame. [Published aggregate](https://raw.githubusercontent.com/rpinho/rct-arithmetic-consistency-audit-2026/47a7b63cc437190eb4eeeac400e02778a0a16d99/results/aggregate.json), [published methods and controls](https://raw.githubusercontent.com/rpinho/rct-arithmetic-consistency-audit-2026/47a7b63cc437190eb4eeeac400e02778a0a16d99/REPORT.md).

## What the projection measures

The unit is one paper in the published query-defined frame. The 15,363 checkable papers come from 31,545 main-set papers. The frame includes secondary reports, pooled analyses and some observational reports. The projection estimates how often one sampled headline flag per flagged paper would validate TRUE and land in each tier, assuming the retained validation sample represents the final flagged frame. Other flags in the same paper can have different impact. The review cannot estimate the prevalence of any conclusion-affecting error per paper across all tables and check families, or the prevalence per unique randomized trial. Endpoint assignments and inferred denominator conventions introduce uncertainty beyond the statistical intervals.

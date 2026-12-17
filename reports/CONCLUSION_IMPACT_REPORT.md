# Census v2: conclusion-impact pyramid

**Status:** done 2026-12-16 (local research only, not released). Parent study: `census_v2_single_kpi_2026`, frozen, read-only.
**Question:** of the papers whose Source Data held a *confirmed* discrepancy, how many have the error in the evidence behind a headline claim?
**Numbers:** `results/summary.json` (aggregate only). Per-paper labels stay in `private/`.

## 1. Result

About **2.5%** of open-access papers with scannable `.xlsx` Source Data (HT estimate 25.1 of 994; Wilson 95% CI 1.7–3.7%; joint two-phase bootstrap 95% CI 1.5–3.7%) have a confirmed discrepancy that touches the primary evidence for a headline claim (Tier 3). That is about a quarter of the papers with a confirmed discrepancy (HT share 25.2%, bootstrap 95% CI 15.7–35.9%). Most confirmed discrepancies (HT share 64.7%) sit in real data that is secondary to the headline.

Tier 3 means "touches the primary evidence for a headline claim". It does not mean "the claim is false". None of the 82 papers showed a demonstrated reversal of a result. For 18 of the 22 Tier 3 papers the raters judged that support for the claim was weakened, for 3 that it was undermined, and for 1 that it was not affected.

## 2. The pyramid

| Level | Quantity | Value | 95% CI |
|---|---|---:|---|
| L1 | Papers the automated scanner flagged | 311 / 994 = 31.3% | Wilson 28.5–34.2% |
| L2 | Flagged papers found benign or explained on audit | 235 / 311 = 75.6% | Wilson 70.5–80.0% |
| L3 | Papers with a verified discrepancy (v2 headline, HT) | 10.02% | bootstrap 7.69–12.54% |
| L4 | Papers where the discrepancy touches primary evidence for a headline claim (Tier 3, HT) | 2.53% | Wilson 1.72–3.70%; bootstrap 1.51–3.67% |

L3 reproduces the v2 KPI exactly: `compute_impact.py` asserts the point estimate and bootstrap CI against the frozen `results/summary.json`, and both asserts passed.

## 3. Tiers

| Tier | Raw count (of 82) | Raw share | HT prevalence (of 994) | HT share of confirmed (bootstrap 95% CI) |
|---|---:|---:|---:|---|
| T1 cosmetic or display | 6 | 7.3% | 0.60% | 6.0% (1.9–11.3%) |
| T2 secondary result affected | 50 | 61.0% | 6.49% | 64.7% (52.8–75.5%) |
| T3 primary evidence affected | 22 | 26.8% | 2.53% | 25.2% (15.7–35.9%) |
| TU unassessable | 4 | 4.9% | 0.40% | 4.0% (0.9–8.5%) |

The 82 confirmed papers break down as 73 flagged papers (all audited) and 9 from the unflagged sample. Unflagged papers are weighted up (100 of 479 and 100 of 204 sampled), so they move the HT figures. The 3 Tier 3 papers in the unflagged "clean" stratum carry weight 2.04 each, about 6.1 of the 25.1 estimated Tier 3 papers (24%). With so few papers behind it, this is the least certain part of the estimate.

## 4. Where the errors sit

- **Locus.** Every Tier 3 paper has the error in a main figure (22 of 55 main-figure cases). None of the 18 Extended Data cases or the 5 Supplementary cases reached Tier 3. All were Tier 2, as the rubric expects unless the abstract claim rests mainly on that panel.
- **Error class.** Cross-condition duplication is the most common class (40 papers: 27 T2, 10 T3, 3 TU). Label, header or unit errors were all Tier 1 (3 of 3). Replicate duplication (5 of 11) and within-series repeats (3 of 3) were the classes that most often reached Tier 3.
- **Stratum.** Tier 3 papers came from every flagged stratum (S1 3, S2 5, S3 2, S4 9) and from the unflagged clean stratum (3).

## 5. Sensitivity (HT prevalence of Tier 3 or the stated set)

| Variant | n_hat | Point | Wilson 95% CI |
|---|---:|---:|---|
| Final adjudicated labels (primary) | 25.12 | 2.53% | 1.72–3.70% |
| Rater A labels only | 25.12 | 2.53% | 1.72–3.70% |
| Rater B labels only | 26.12 | 2.63% | 1.80–3.82% |
| Tier 3 by both raters | 24.12 | 2.43% | 1.64–3.58% |
| Tier 3 by either rater | 27.12 | 2.73% | 1.88–3.94% |
| Plus the 3 UNRESOLVED flagged papers counted as Tier 3 | 28.12 | 2.83% | 1.97–4.06% |
| Tier 3 + TU (upper bound) | 29.12 | 2.93% | 2.05–4.17% |
| Tier 3 at HIGH confidence by both raters only | 2.00 | 0.20% | 0.06–0.73% |
| Tier 2 + Tier 3 (real plotted data affected) | 89.61 | 9.02% | 7.39–10.96% |

Across rater choice, adjudication and the unresolved papers, the Tier 3 estimate stays between 2.4% and 2.9%. The HIGH-confidence row shows how uncertain the individual calls are: both raters were highly confident for only 2 of the 22 Tier 3 papers. Most Tier 3 calls depend on judging a panel's role from the abstract and figure titles.

## 6. Method

- **Unit.** The 82 papers with at least one `CONFIRMED_DISCREPANCY` in the frozen v2 audit, each classified by its most severe confirmed discrepancy.
- **Rubric.** `RUBRIC.md`, frozen before any rating (sha256 `e05dac07…0f8ca3`, recorded 2026-12-17T00:23:02Z in `private/rubric_freeze.sha256`; unchanged at analysis time). It has four tiers plus tie-breaks and judges consequence, not intent. It does not re-adjudicate whether the discrepancy exists.
- **Evidence per paper.** A compact context built by `code/build_contexts.py`: the v2 adjudication note, the archived abstract, all figure titles, and the full archived caption of the affected figure where one exists. No external lookups and no re-analysis.
- **Raters.** Two independent raters (A and B) each rated all 82 papers in four batches, blind to each other's files. Rater B's fourth batch stopped after 16 of 21 papers, and a fresh Rater B instance rated the remaining 5.
- **Agreement.** Raw agreement was 78/82 (95.1%), Cohen's κ (4 categories) 0.913, and quadratic-weighted κ on T1–T3 0.922 (n = 78). The disagreements were T2/T3 three times and T1/T2 once.
- **Adjudication.** I settled the 4 disagreements with the rubric's tie-breaks: 1 went to T3 and 3 to T2. Where the raters agreed on the tier, the other fields followed a fixed rule: Rater A's locus and error class, the milder claim effect of the two, and the lower confidence of the two.
- **Estimator.** The same two-phase stratified Horvitz–Thompson estimator as the v2 KPI, with outcome = "confirmed AND final tier = T". The CIs are Wilson on the HT-effective count, Clopper–Pearson on the rounded count, and the joint two-phase bootstrap (B = 20,000, seed 20261217). Shares of confirmed papers come from a joint multinomial version of the same bootstrap. All functions are imported from the frozen `compute_single_kpi_v2.py` (sha256 recorded in `summary.json`).
- **Run.** `uv run --no-project --with numpy python -I code/compute_impact.py ../census_v2_single_kpi_2026 .` The system `python3` has no numpy, so the script ran in a throwaway uv environment.

## 7. Limits

- **The raters are not independent humans.** Both are instances of the same language model, reading the same compact context. The high κ partly reflects shared priors, so read it as a consistency check, not as human inter-rater reliability. A human re-rating of the 22 Tier 3 papers and a random sample of the Tier 2 papers would be the right next check.
- **The evidence is thin by design.** Raters saw figure titles and archived captions, not the workbook cells, the full Methods or the SI PDF. Supplementary captions are mostly missing, so those papers were judged by location. A panel's role (primary or supporting) was inferred from the abstract and the figure titles. This drives the Tier 2/3 boundary and the low share of HIGH-confidence calls.
- **The unflagged stratum is small.** The 9 confirmed unflagged papers, 3 of them Tier 3, carry weight about 2–4.8 each. Their labels move the HT estimate far more than any single flagged paper does.
- **Tier 3 is not a finding of a wrong conclusion.** No claim was re-tested, and the tier says where an error sits, not whether the claim fails.

## 8. Privacy check

`CONCLUSION_IMPACT_REPORT.md`, `results/summary.json`, `RUBRIC.md` and `code/` were scanned for every packet ID, internal paper key, DOI and journal name in the v2 key map (1,533 strings), for the opening of each of the 82 archived abstracts, and for generic DOI patterns. The scan found 0 paper identifiers. Per-paper ratings, contexts and the adjudication notes stay in `private/`.

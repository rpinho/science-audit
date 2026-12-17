# Spreadsheet source-data audit of eLife, PLOS, Science, PNAS, and Cell Press

[![v5.0.0 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25349464.svg)](https://doi.org/10.5281/zenodo.25349464)

This audit asked how often a paper's deposited spreadsheets contained a discrepancy and how often correcting one changed a primary comparison. The assembled cohorts contained 1,000 papers from eLife and PLOS and 400 from Science, PNAS, and Cell Press. Each paper had at least one scannable workbook. eLife and PLOS used publisher and same-version PubMed Central retrieval routes. The other cohort required a matching public PubMed Central deposit. Estimates describe these assembled cohorts and their available deposits.

| Paper-level estimate | eLife + PLOS (N = 1,000) | Science + PNAS + Cell Press (N = 400) |
|---|---:|---:|
| Any confirmed discrepancy under Amendment 01 | **54.0%** (46.90%–61.10%) | **39.1%** (34.50%–44.00%) |
| Trigger-qualified variant | **40.7%** (33.60%–47.80%) | **33.3%** (28.75%–38.25%) |
| Demonstrated change in a primary comparison among nominated findings | **0.500%** (0.50%–3.10%) | **0.000%** (0.00%–1.50%) |

The referee rechecked ten nominated papers against the source data. A primary comparison changed direction or crossed its documented significance threshold in 5 of 9 eLife and PLOS nominees and 0 of 1 Science, PNAS, and Cell Press nominees. Other papers were outside this recheck, so missed changes remain possible. The measured endpoint is a change in a specific primary comparison.

![Grouped chart showing the weighted shares for five types of confirmed discrepancies in both cohorts](figures/science_pnas_cell_elife_plos_pyramid.png)

## Amendment 01, agreement, and referee decision

**Amendment 01** was adopted after sampling, scanning, and inspection of aggregate alert counts, before any first-pass submissions or unsealing. It replaced the planned timed, sequential review with parallel blind passes using an evidence checklist and no minimum duration. Reviewers examined scales and units, repeated values, calculated summaries, intervals and percentages, and the links between captions, formulas, and data. The amended reconciliation includes confirmed discrepancies found away from a scanner alert. For flagged papers, the trigger-qualified variant requires a verified finding that matches an alert. Both variants use the same rule for unflagged papers. The variant approximates the prespecified paper-level measure. The planned dual verification of all 9,360 alerts was omitted, so hit-level scanner precision remains unmeasured.

The independent first-pass reviews agreed on 429 of 719 discrepancy labels. Three-way Cohen's kappa was **0.31** (0.3052 unrounded), and binary kappa for confirmed versus other labels was 0.3808. Impact-grade agreement remains unmeasured. The first pass used Codex for 494 packets and Claude for 225, with Gemini completing the second pass. A single Claude adjudicator reviewed each of 489 routed packets, including 138 from Claude's first-pass subset in separate contexts. The 230 packets both passes called benign bypassed adjudication. The process log recorded residual identity cues.

Codex's independent AI referee moved from [R1 major revisions](referee/REFEREE_R1_CODEX.md) to [R2 **ACCEPT**](referee/REFEREE_R2_CODEX.md) after the [response and revision](referee/RESPONSE_R1.md). R2 reproduced the endpoint totals and intervals and verified the revised strict primary-comparison grades. Ricardo Pinho directed the audit. AI systems performed the masked reviews, adjudication, and referee checks. The referee decision came from Codex.

## Full results

Each confirmed paper contributes to its most severe assessable impact category. The estimated shares use stratified Horvitz–Thompson weights. The bold 95% intervals are exact conditional hypergeometric intervals for these finite cohorts under the fixed audit allocation. They cover sampling uncertainty. Reviewer and impact-classification uncertainty are outside their scope. Wilson and Clopper–Pearson intervals are binomial reference calculations, and the frozen bootstrap omits finite-population correction for partially sampled strata. Weighted paper totals can be fractional.

### eLife + PLOS (A2, N = 1,000)

| Endpoint | Estimate | Exact conditional hypergeometric | Wilson | Clopper–Pearson | Bootstrap (10,000) | Weighted papers |
|---|---:|---:|---:|---:|---:|---:|
| Demonstrated change in a primary comparison | 0.500% | **0.50%–3.10%** | 0.21%–1.17% | 0.16%–1.16% | 0.10%–1.00% | 5.000 |
| Wrong headline number, takeaway intact | 10.36% | **6.90%–15.70%** | 8.62%–12.40% | 8.58%–12.46% | 7.05%–14.12% | 103.590 |
| Secondary panel or analysis error | 24.98% | **19.90%–31.50%** | 22.40%–27.76% | 22.34%–27.81% | 20.34%–29.84% | 249.800 |
| Harmless or cosmetic slip | 15.12% | **10.60%–21.20%** | 13.03%–17.47% | 12.94%–17.47% | 10.93%–19.68% | 151.160 |
| Impact unassessable | 3.00% | **1.40%–7.00%** | 2.11%–4.26% | 2.03%–4.26% | 1.23%–5.18% | 30.050 |
| Amended paper-level reconciliation | 54.0% | **46.90%–61.10%** | 50.86%–57.03% | 50.85%–57.12% | 48.21%–59.69% | 539.600 |
| Trigger-qualified variant | 40.7% | **33.60%–47.80%** | 37.66%–43.73% | 37.64%–43.82% | 34.98%–46.43% | 406.600 |
| No confirmed discrepancy | 46.0% | **38.90%–53.10%** | 42.97%–49.14% | 42.88%–49.15% | 40.31%–51.79% | 460.400 |
| Primary-claim values affected (top two impact rows) | 10.86% | **7.40%–16.20%** | 9.08%–12.94% | 9.04%–13.00% | 7.52%–14.63% | 108.590 |
| Demonstrated primary change assuming a 0.05 threshold for the disputed contrast | 1.031% | **0.60%–4.10%** | 0.57%–1.87% | 0.48%–1.83% | 0.20%–2.33% | 10.310 |
| Both first-pass reviewers called confirmed | 28.6% | **23.00%–35.40%** | 25.93%–31.53% | 25.82%–31.51% | 23.68%–33.88% | 286.470 |
| Either first-pass reviewer called confirmed | 59.0% | **51.80%–66.00%** | 55.90%–61.98% | 55.88%–62.07% | 53.14%–64.65% | 589.740 |
| Confirmed or unresolved after reconciliation | 64.5% | **57.30%–71.20%** | 61.52%–67.44% | 61.44%–67.47% | 58.86%–70.15% | 645.400 |

Of 466 reviewed papers, 271 were confirmed. The five impact rows contain 5, 50, 143, 60, 13 reviewed papers in table order. **No confirmed discrepancy** includes **45 unresolved reviewed papers**.

Confirmed in the reviewed sample were 179/266 flagged papers and 92/200 unflagged papers. Of the 179 confirmed flagged papers, 46 had a trigger-qualified finding.

### Science + PNAS + Cell Press (A3, N = 400)

| Endpoint | Estimate | Exact conditional hypergeometric | Wilson | Clopper–Pearson | Bootstrap (10,000) | Weighted papers |
|---|---:|---:|---:|---:|---:|---:|
| Demonstrated change in a primary comparison | 0.000% | **0.00%–1.50%** | 0.00%–0.95% | 0.00%–0.92% | 0.00%–0.00% | 0.000 |
| Wrong headline number, takeaway intact | 1.25% | **1.25%–2.75%** | 0.54%–2.89% | 0.41%–2.89% | 0.25%–2.50% | 5.000 |
| Secondary panel or analysis error | 20.87% | **17.25%–25.25%** | 17.17%–25.12% | 16.88%–25.06% | 15.54%–26.63% | 83.475 |
| Harmless or cosmetic slip | 14.59% | **11.75%–18.50%** | 11.47%–18.39% | 11.20%–18.34% | 10.11%–19.49% | 58.376 |
| Impact unassessable | 2.34% | **1.25%–4.75%** | 1.25%–4.34% | 1.03%–4.23% | 0.50%–4.77% | 9.366 |
| Amended paper-level reconciliation | 39.1% | **34.50%–44.00%** | 34.40%–43.92% | 34.19%–43.97% | 32.65%–45.65% | 156.218 |
| Trigger-qualified variant | 33.3% | **28.75%–38.25%** | 28.86%–38.06% | 28.65%–38.10% | 27.05%–39.78% | 133.218 |
| No confirmed discrepancy | 60.9% | **56.00%–65.50%** | 56.08%–65.60% | 56.03%–65.81% | 54.35%–67.49% | 243.782 |
| Primary-claim values affected (top two impact rows) | 1.25% | **1.25%–2.75%** | 0.54%–2.89% | 0.41%–2.89% | 0.25%–2.50% | 5.000 |
| Demonstrated primary change assuming a 0.05 threshold for the disputed contrast | 0.000% | **0.00%–1.50%** | 0.00%–0.95% | 0.00%–0.92% | 0.00%–0.00% | 0.000 |
| Both first-pass reviewers called confirmed | 18.9% | **15.25%–23.25%** | 15.36%–23.02% | 15.27%–23.19% | 13.72%–24.45% | 75.564 |
| Either first-pass reviewer called confirmed | 45.3% | **40.50%–50.00%** | 40.45%–50.16% | 40.30%–50.27% | 38.69%–52.07% | 181.040 |
| Confirmed or unresolved after reconciliation | 52.2% | **47.25%–57.00%** | 47.28%–57.02% | 47.23%–57.24% | 45.32%–58.86% | 208.683 |

Of 253 reviewed papers, 98 were confirmed. The five impact rows contain 0, 5, 50, 38, 5 reviewed papers in table order. **No confirmed discrepancy** includes **35 unresolved reviewed papers**.

Confirmed in the reviewed sample were 26/53 flagged papers and 72/200 unflagged papers. Of the 26 confirmed flagged papers, 3 had a trigger-qualified finding.

The primary-comparison sensitivity assumes a 0.05 decision threshold for one eLife/PLOS contrast with an undocumented threshold. The both/either rows apply alternative rules to the two first-pass labels.

## Release files

- [Final report](FINAL_REPORT_A2_A3_PYRAMID.md)
- [Aggregate results](results/final_summary_a2_a3.json)
- [Final privacy receipt with per-file positive controls](results/privacy_scan_final.json)
- [Round 1 referee report](referee/REFEREE_R1_CODEX.md), [author response](referee/RESPONSE_R1.md), and [Round 2 acceptance](referee/REFEREE_R2_CODEX.md)
- [Publication figure](figures/science_pnas_cell_elife_plos_pyramid.png)

## Citation

Pinho, R. (2026). *The Conclusion-Impact Pyramid: Spreadsheet Source-Data Audit of eLife, PLOS, Science, PNAS, and Cell Press* (v5.0.0). Zenodo. [10.5281/zenodo.25349464](https://doi.org/10.5281/zenodo.25349464)

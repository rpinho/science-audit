# Independent referee report on the Conclusion-Impact Pyramid audits

16 December 2026. Local review of frozen audit inputs and archived public sources.

## Verdicts for publication

| Headline | Verdict | Wording or correction |
|---|---|---|
| Nature Portfolio, 31.3% flagged and 75.6% of flags benign or explained | **ACCEPT** | The counts are 311/994 and 235/311, respectively. The second denominator is flagged papers, and three flags remained unresolved. |
| Nature Portfolio, 10.02% with a confirmed discrepancy | **ACCEPT** | The weighted estimate reproduces for the 994 scannable open-access papers in the audit frame, with a joint-bootstrap interval of 7.69–12.54%. Confirmation follows the audit's detection and adjudication procedures. |
| Nature Portfolio, T1 0.60%, T2 6.49%, T3 2.53%, TU 0.40% | **ACCEPT_WITH_EDITS** | The estimates and reported intervals reproduce. Say “about 2.5% of papers in the scannable open-access audit frame had a confirmed discrepancy affecting primary evidence for a headline claim.” Describe the bootstrap as model-based and keep Tier U visible. |
| Nature Portfolio, about a quarter of confirmed cases are Tier 3 | **ACCEPT** | The HT-weighted share is 25.2%, with a joint-bootstrap interval of 15.7–35.9%. The observed count is 22 of 82. |
| Nature Portfolio, zero demonstrated reversals | **ACCEPT_WITH_EDITS** | “The archived review documented zero reversals among the 82 confirmed cases.” Corrected analyses were unavailable, and this is a count of what the review demonstrated. |
| Simmons Research/008, 20/100 papers and 29 findings | **ACCEPT** | “The public ledger lists 29 findings across 20 of 100 selected top-cited open-access papers.” The ledger contains 20 distinct paper IDs and 20 distinct DOIs. |
| Simmons Research/008, 29/29 real and zero false positives | **REJECT** | “Six requested spot-checks reproduced a published inconsistency. The prior review classified three citations as weak and one finding as partly unverified.” The ledger retained 29 of 30 screened-in findings after its defense pass. A zero-false-positive claim about the retained set is stronger than the evidence. |
| Simmons Research/008, only 1 or 1–2 Tier 3 papers per 100 | **ACCEPT_WITH_EDITS** | “I identified two Tier 3 cases in the reviewed ledger, with one central model-fit case still unassessable.” The second case follows the rubric's express coverage of specific abstract claims. This is a count identified in a targeted review, with no verified upper bound for the 100 papers. |
| @melissa, 8 cases, 12 listed pairs, 12 papers | **ACCEPT** | These are the counts for the two archived batches of the case series. The page also discusses an additional within-paper overlap in a correction note. A screening denominator for the case series is unavailable. |
| @melissa, 12/12 pairs real | **ACCEPT_WITH_EDITS** | “The first recheck reported 12 matches. An independent spot-check reproduced all four selected overlaps from the original published figures.” |
| @melissa, 8/8 Tier 2 and zero Tier 3 | **REJECT** | Two of the four spot-checked cases meet Tier 3 under the primary-evidence rule. The impact on corrected effect sizes and significance remains unknown. |

## 1. Nature Portfolio

### Blind review

I drew 13 packets uniformly without replacement from all 82 before drawing 12 more from the remaining main-figure candidates. Candidate screening used the adjudication note and figure references. I replaced one candidate whose main-figure hit was explicitly benign, leaving 25 distinct packets with 12 confirmed main-figure draws. I froze the complete verdicts and their rationales with a SHA-256 checksum before opening Claude's ratings, report or results. The rubric took the archived discrepancy as confirmed. I assessed its bearing on the paper's claims using the adjudication notes, abstracts, figure titles and available affected captions. Some captions contained only a figure title.

| Draw | T1 | T2 | T3 | TU | Agreement with Claude's final tier |
|---|---:|---:|---:|---:|---:|
| Uniform draw | 1 | 9 | 2 | 1 | 12/13 |
| Main-figure draw | 1 | 4 | 7 | 0 | 10/12 |
| Total | 2 | 13 | 9 | 1 | 22/25 |

All three disagreements had weight 1. One moved T1 to T2 because the caption describes morphology variables entering an analysis and the archive leaves the use of the defective columns open. One moved T3 to T2 because the affected comparator supports a cellular assay while the abstract's main mechanism is tested separately. Claude's T3 is defensible if the faulty comparator could invalidate the main-figure significance call. One moved T2 to T3 because I read the affected kinetic comparison as direct evidence for the headline mechanism. Claude's T2 is defensible given the other direct experiments and the distinction between a faulty aggregate summary and the per-experiment slope calculation.

Replacing only the 25 reviewed labels in the 82-paper rating set yields **T1 0.50%, T2 6.59%, T3 2.53%, TU 0.40%**. The two changes across the T2/T3 boundary cancel in the HT total. Applied individually, they move Tier 3 to **2.43% or 2.63%**. The replacement is a sensitivity check. The sample deliberately enriches main figures and includes only one upweighted unflagged paper, so it gives limited independent coverage of the labels that contribute most to sampling uncertainty. No blind rating demonstrated a reversal. Claude's Tier 3 claim-effect tally also reproduces as 18 weakened, 3 undermined and 1 unaffected.

### Independent reproduction

I joined all 511 adjudications to the sampling frame and verified that the 82 confirmed packets exactly matched the final ratings. I matched the underlying A and B JSONL ratings to the stored records and recalculated the totals from the final adjudicated tiers. All flagged papers were audited, and 100 papers were audited in each of the two unflagged strata, whose sizes were 479 and 204. Each confirmed paper contributes the reciprocal of its sampling fraction to the estimated count for its assigned tier. I recomputed Wilson limits and rewrote both bootstrap calculations independently using the published 20,000-replicate procedure and seed. I matched the archived prevalence and share intervals to their stored precision. All five published input digests matched the files used.

| Tier | Observed count | HT count | HT prevalence | Wilson 95% | Joint-bootstrap 95% |
|---|---:|---:|---:|---:|---:|
| T1 | 6 | 6.00 | 0.60% | 0.28–1.31% | 0.20–1.11% |
| T2 | 50 | 64.49 | 6.49% | 5.12–8.19% | 4.50–8.74% |
| T3 | 22 | 25.12 | 2.53% | 1.72–3.70% | 1.51–3.67% |
| TU | 4 | 4.00 | 0.40% | 0.16–1.03% | 0.10–0.80% |
| All confirmed | 82 | 99.61 | 10.02% | 8.31–12.04% | 7.69–12.54% |

Use the bootstrap interval as the reported model-based interval and describe its limits. Wilson uses the fractional HT count with a denominator of 994, which is a binomial approximation for this design. The bootstrap perturbs stratum sizes and resamples within strata. Despite the parent function's docstring, its binomial draws for the partially sampled strata apply no finite-population correction. Its plug-in zero also keeps the estimated Tier 3 rate at zero in every replicate of the 479-paper stratum, where 0 of 100 sampled papers were Tier 3. Under simple random sampling without replacement, that zero permits up to 12 Tier 3 papers in that stratum at a standalone one-sided 95% limit. That corresponds to 1.21 percentage points of the 994-paper frame and illustrates a source of uncertainty outside that plug-in resampling step. Neither reported interval propagates uncertainty about tier judgments or discrepancy detection.

## 2. Simmons, Research/008

The archived public ledger gives 154 initial flags on 57 papers. The defense step examined 30 and retained 29. The unique-paper count survives deduplication, and 100 is the ledger's selected-paper denominator. Using the prior review's own labels, excluding the three weak citation findings and the one partly verified finding leaves **25 findings across 19 papers**. The three weak findings are all on one paper, and the partly verified finding shares a paper with another retained finding. This sensitivity shows why 20/100 is best presented as a ledger count. The separate Research/009 ledger reports 298/1,000 papers, or 29.8%. [Archived source's public audit page](https://deniabilitylabs.com/paper-audit)

| Finding | Independent check and impact |
|---|---|
| **#1** | **TU.** χ²(10) = 0.066 gives p ≈ 1, versus printed p = .002. The printed RMSEA of .370 exceeds .085. The fit block is internally inconsistent, and the correct fit of the primary model is unknown. |
| **#2** | **T3.** Critical ratios 1.166 and 0.393 agree with coefficient/SE and give two-sided p = .244 and .694, versus printed .043 and .094. These are the two feedback paths behind the abstract's first result. The quantile analysis gives some tail-specific support, with near-zero median estimates and no reported standard errors in the table. It cannot resolve the SEM inconsistency. |
| **#5** | **T2.** The text denies a direct association while giving a coefficient of .259 and p = .038. The separately reported indirect effect has a bootstrap interval of −.310 to −.046 and supports the mediation claim. |
| **#6** | **T2 for the ledgered comparison.** The control-arm paired t(33) = −12.251 gives p ≈ 8.0 × 10⁻¹⁴, contrary to the prose. The abstract's direct posttest comparison is reported separately. The paired-test table also gives experimental df = 40 despite 35 experimental students in the methods, so the reconciliation of sample counts and gains remains open. |
| **#19** | **Provisional T2.** The printed SFVA coefficient and SE imply p = .662, and the gender row implies p ≈ .00089. An SE of .03 would fit the first row's printed significance, and another model supports the association. That model uses the same sample and a different specification. The two inconsistent rows belong to the moderated model, so a cosmetic correction is a hypothesis pending model output. |
| **#20** | **T2 with an unresolved significance call.** β/SE = 3.96 implies p ≈ .000076, while printed t = 1.848 implies p ≈ .0647, and printed p = .035 implies t ≈ 2.11. In Table 8, the other 41 rows with numerical p-values agree within .001 with the two-sided t calculation. A change to t alone cannot reconcile this row under that convention. The affected term is one specific interaction, and the paper also reports other pathways. |

**#10 is a second Tier 3 case.** I checked the publisher's abstract and Table 6 because the prior review itself described a conflict at the abstract level. One of the paper's three numbered abstract results names river systems as significant for spatial distributions. The geodetector table is the primary inferential evidence for that comparison and reports p = .148 and .517 for the two outcomes. Population density and cultural history also each fail the significance cutoff for one outcome. The other spatial findings and other supported factors can stand alongside this narrower correction. Counting only #2 as Tier 3 requires a narrower standard that drops a specific, contradicted abstract result when the broader study still has support.

## 3. @melissa

I checked the archived case page and aligned four pairs cropped from the archived original PMC figures. I chose two microscopy examples and two cross-paper blots to cover representative panels and quantified endpoints. The correlations below use the aligned detail after high-pass filtering for microscopy or removal of the row mean for blots. The same search on 4–8 unrelated panels or strips supplies a maximum comparison score for each pair. These are diagnostic alignment scores from chosen regions.

| Public pair | Match / maximum control | Impact call |
|---|---:|---|
| **g_0** | .872 / .231 | **T2.** A shared tissue patch appears under two ages. The affected panels are representative micrographs. The figure presents a separate five-mice-per-group age-series count, whose link to the reused field is unknown. |
| **1_0** | .797 / .318 | **T2, borderline.** The same dendritic pattern appears under incompatible region, donor and section-thickness labels. The reused field undermines the morphological illustration. The larger series carries the ordered-progression and neuronal-loss findings. A claim specifically about the identity of that field loses its direct evidence. |
| **3_1** | .983 / .717 | **T3 for the earlier paper's specific phosphorylation claim.** The same strip is labelled GAPDH and total IκB in the two papers. Earlier Figure 3D explicitly quantifies p-IκB/GAPDH and its abstract claims suppressed IκB phosphorylation. Later Figure 8D uses p-IκB/GAPDH as well, so the total-IκB display in the later paper is supporting evidence. |
| **2_2** | .991 / .680 | **T3.** The strip is labelled p-GSK-3β in one study and NEP in the other. Each is a quantified endpoint and each abstract specifically claims an effect on that endpoint. The correction replaces the Figure 4D β-actin strip, and the NEP match persists in the corrected figure. |

Both Tier 3 calls concern the published evidence for specific mechanistic claims. Other assays support broader findings, and the archived images cannot establish which samples produced the strips or how corrected densitometry would change. Report the four confirmations as a spot-check of the earlier 12-pair review. [Public case series](https://rtrd.dev/duped/alz/)

The frozen blind ratings, per-paper comparison and reproduction scripts are in the restricted local `private/` directory.

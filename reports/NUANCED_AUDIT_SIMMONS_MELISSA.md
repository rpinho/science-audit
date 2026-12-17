# Nuanced audit: Simmons (deniabilitylabs.com) and @melissa (rtrd.dev/duped/alz/)

Independent re-check, 2026-12-16. Public sources only: the two sites, PMC/NCBI, nature.com and mdpi.com article pages, Crossref, arXiv, Open Library. No sign-ins, no paywalls, no outreach. Both sites served plain HTTP 200 pages with no Cloudflare or CAPTCHA wall. I did not view the X posts themselves, because X needs a login. So the tweet wordings ("30% of academic papers lied") are taken as given in the brief.

Tone note: the errors below are described as errors, inconsistencies or overlaps. Nothing here speaks to how they arose. Only the authors' files can settle that.

## Bottom line

| | Simmons, 100-paper audit (Research/008) | @melissa, /duped/alz/ |
|---|---|---|
| What was claimed | 29 errors in 20 of 100 top-cited OA papers | 8 cases, 12 image pairs, 12 papers |
| Detection holds up? | **Yes.** 29/29 are real issues. 0 false positives. 23 hold exactly as written, 3 are real but weak (loose citations), 2 are real but their consequence is overstated, and 1 is partly unverifiable. | **Yes.** 12/12 pairs confirmed against the original PMC figures, with controls. A 13th overlap she mentions (rotated BACE-1 strip) was also confirmed. |
| Conclusion impact (findings) | T1 20 · T2 7 · T3 1 · TU 1 | T1 0 · T2 12 · T3 0 · TU 0 |
| Conclusion impact (papers, worst finding) | T1 11 · T2 7 · T3 1 · TU 1 | all 8 cases T2 |
| Main framing issue | "20/100 failed" (and a "30%" figure that matches the *other*, 1,000-paper audit) counts citation slips and result-changing errors the same way. Only 1 of 100 papers (2 if you count the unassessable one) has a verified problem with its main conclusion. | There is no denominator, so the page is a case series, not a prevalence estimate, and it doesn't claim otherwise. The r values come without unrelated-panel baselines, and for blots those baselines matter (unrelated strips score raw r ≈ 0.8–0.9). |

Both pieces do what careful screening should: they find real things, and they show their evidence. Where they could be sharper is in saying what each finding does to the paper's conclusion.

---

## Study 1: Dr. Josh C. Simmons, Plausible Deniability Labs

### 1. Fetch
- `https://deniabilitylabs.com/paper-audit` and `/reports/paper-audit/ledger.json` (143 KB, 29 findings, generated 2026-12-15).
- The homepage also links a newer **Research/009 "forensic psychology audit"**: `/psych-audit` and its ledger (1,000 papers, 298 flagged, 301 findings, generated 2026-12-16). I spot-checked it too, because its 29.8% is where a "30%" figure most plausibly comes from.
- SHA-256 of the files and the raw copies are in `raw/simmons/`.

### 2. Headline vs data
- **The paper rate is 20/100 = 20%. The 29 is a count of findings** (some papers have 2–3). "29 errors in 100 papers" is accurate. "29%" or "30% of papers" would not be, for this audit.
- **"30%" matches Research/009**, the 1,000-paper psychology audit (298/1,000 = 29.8%), not Research/008. If the tweet attached "30%" to the 100-paper audit, it merged the two. "Lied" implies intent, which neither ledger claims: both say "errors".
- **Selection.** The sample is the top-cited OA papers from 2023–2025 in four venues, merged by citation count, so it is not balanced: Humanities and Social Sciences Communications 61, Frontiers in Psychology 16, Religions 14, Frontiers in Sociology 9. All four are high-volume OA journals. The page says this itself ("not a claim about every academic field"). The headline "academic papers" does not.
- **Pipeline and the "floor" claim.** There were 154 raw flags on 57 papers. Only the top 30 by severity went to the adversarial "defense" pass, which kept 29 and dropped 1. The other 124 flags were never adjudicated. So 20% is a floor on *confirmed* errors in this sample, as stated. But the defense pass is part of the same pipeline, not an independent blinded check. My re-check (below) is that external check, and it comes out well.
- **Taxonomy.** 17 findings are quote/source misrepresentation (9 papers), 11 are statistical decision errors (11 papers), and 1 is a ghost citation. There are no hallucinated-image or page-number categories as such. Two page-number problems (#27, #29) are filed under source misrepresentation.
- **Base rates for context.** Nuijten et al. 2016 (doi:10.3758/s13428-015-0664-2) found that about half of psychology papers with NHST had at least one inconsistent p-value, and about 1 in 8 had a gross one. Jergas & Baethge 2015 (doi:10.7717/peerj.1364) put quotation errors in medical journals at 25.4% overall and 11.9% major. So 20% of papers with a confirmed citation or stats error sits within known base rates, not above them. The novelty here is the tooling and the open ledger, not an unusually bad literature.

### 3. Independent verification (all 29 findings)
Method codes: **Q** = the verbatim quote was found in the live OA full text (PMC JATS for the 7 Frontiers papers, nature.com HTML plus table pages for the 10 HSSC papers, mdpi.com for the 3 Religions papers). **S** = the statistic was recomputed with scipy (`raw/simmons/stats_recompute.json`). **C** = the cited work's metadata was checked on Crossref, arXiv or Open Library. **K** = checked against the public record.

Result: **HOLDS 23 · HOLDS_WEAK 3 · HOLDS_FRAMING_OVERSTATED 2 · PARTIAL_UNVERIFIED 1 · FALSE_POSITIVE 0.** Every recomputed number matched the ledger to the stated precision.

Notable nuances:
- **#19 (Table 3, SE = 0.32).** In this standardized model every other SE is 0.03–0.06, and the same effect is significant in Table 2 (β = −0.23, SE = .03). SE 0.32 is almost certainly a typo for 0.03. That makes it a table slip, not "significance flipped in both directions".
- **#20 (t = 1.848).** β/SE = 0.103/0.026 = 3.96 (p ≈ 7e-5), and the printed p = 0.035 also says significant. Only the t disagrees. The ledger treats the t as the correct number. The simplest reading is that the t was mistyped, so the conclusion stands.
- **#16, #17, #26 (Religions 15:290).** These are tangential, analogical citations (legal-personhood and digital-health sources cited for religion-and-AI claims). They are weak support, not inversions. "Misrepresentation" is a strong label for them.
- **#27 (Ghazālī).** The reference list does confirm that "2000" = *The Incoherence of the Philosophers* while the quote is from *al-Munqidh*. The 1980 page claim needs the print edition, which I could not check.
- **#2 (HSSC 2025, AI-feedback EFL).** This is the one Tier 3 finding. C.R. 1.166 gives p = 0.244 and C.R. 0.393 gives p = 0.694, but they are printed as 0.043** and 0.094*. These two SEM paths are the first result stated in the abstract. The quantile-regression "robustness" table (Table 6) prints no SEs, shows CAIF ≈ 0.02 at the median, and has an inverted star legend, so it can't carry the claim.
- **#1 (Frontiers in Sociology).** χ²(10) = 0.066 gives p ≈ 1.000, but p = 0.002 is printed, and RMSEA 0.370 is described as "lower than 0.085". The fit block is impossible as printed, so whether the SEM fits can't be judged. I rated it Tier U, not Tier 3.
- **#3/#4/#18 (Frontiers in Psychology 2025, 180 citations).** The quotes and the Crossref titles are exactly as the ledger says. Several sentences also attach specific figures ("180 architecture students", "+35%", "25% decrease") to sources that contain nothing like them. That matters for anyone citing the review section, but the paper's own survey results are untouched (Tier 1).

### 4. Conclusion-impact pyramid (Simmons, 29 findings / 20 papers)

| Tier | Findings | Papers (worst finding) |
|---|---|---|
| TIER_1_COSMETIC_OR_CITATION_SLIP | 20 | 11 |
| TIER_2_SECONDARY_RESULT_AFFECTED | 7 | 7 |
| TIER_3_PRIMARY_CONCLUSION_AFFECTED | 1 | 1 |
| TIER_U_UNASSESSABLE | 1 | 1 |

By category: all 17 source-misrepresentation findings and the 1 ghost citation are Tier 1. Of the 11 statistical findings: 7 Tier 2, 2 Tier 1 (#19, #20), 1 Tier 3 (#2), 1 Tier U (#1).

Full per-finding table:

| # | Paper (DOI) | Type | Our check | Verdict | Tier | Note |
|---|---|---|---|---|---|---|
| 1 | 10.3389/fsoc.2023.1273371 | stats | QS | HOLDS | TU | chi2(10)=0.066 gives p~1.000 not 0.002 (recomputed); RMSEA 0.370 is not < 0.085. The fit block is internally impossible either way, so whether the SEM fits cannot be judged from the paper: if RMSEA 0.370 is real the SEM inference is unsupported (Tier 3); if it is a typo (e.g. 0.037) the slip is cosmetic (Tier 1). |
| 2 | 10.1057/s41599-025-05817-5 | stats | QS | HOLDS | T3 | C.R.=1.166 -> p=0.244 and C.R.=0.393 -> p=0.694 (recomputed), printed 0.043** and 0.094*. These two SEM paths (corrective/motivational AI feedback -> self-reflection) are the first headline result in the abstract. The quantile-regression robustness table (Table 6) prints no SEs, shows CAIF ~0 at the median, and uses an inverted star legend, so it cannot rescue the claim as printed. |
| 3 | 10.3389/fpsyg.2024.1455015 | source | QC | HOLDS | T1 | Crossref: 10.1016/j.segan.2024.101292 is an EV charging-station layout paper; arXiv 2402.05439 is an RL temporally-extended-actions paper. Literature-review citations; the paper's own survey/SEM results are not touched. |
| 4 | 10.3389/fpsyg.2024.1455015 | source | QC | HOLDS | T1 | Crossref: Giancola 2022 = trait EI/divergent-thinking study; Wagan 2021 = exercise dependence. The specific figures attributed to them (180 architecture students, +35%) are not in those sources. Literature review only. |
| 5 | 10.3389/fpsyg.2023.1164288 | stats | Q | HOLDS | T2 | Text says no direct association while printing gamma1'=.259, p=.038. Affects the direct-path interpretation; the mediation finding the paper is built on is intact. |
| 6 | 10.1057/s41599-023-01914-5 | stats | QS | HOLDS | T2 | Table 12 control-group paired t(33)=-12.251 (p=8e-14) vs prose "more significant than 0.05 ... did not significantly affect". Secondary claim about the control arm; but the PBL-superiority inference leans on within-group contrasts, so the error weakens (does not by itself reverse) the main comparison. |
| 7 | 10.1057/s41599-023-02132-9 | stats | QS | HOLDS | T2 | Back-to-back sentences give opposite directions; recomputed p=0.41 if +/- are SEs (supported by SE ratio^2 = n ratio). One gender sub-comparison; the stereotype-consistency effect (main thesis) is untouched. |
| 8 | 10.3389/fpsyg.2023.1255594 | stats | QS | HOLDS | T2 | B=0.41, SE=0.29 -> z=1.41, p=0.157 two-tailed / 0.079 one-tailed vs printed 0.046. Pretest x course moderation is a secondary claim; widespread Table 3 inconsistency lowers confidence in the table as a whole. |
| 9 | 10.1057/s41599-024-04109-8 | stats | QS | HOLDS | T2 | F(2,86)=4.82 -> p=0.010, printed 0.056 "marginal". The paper uses control-arm non-significance to argue "distinctive benefits"; the right test is group x time. Two neighbouring cells (fluency F=2.85 -> p=0.063 printed 0.141; accuracy F=2.16 -> 0.122 printed 0.134) are also off but do not cross 0.05. |
| 10 | 10.1057/s41599-025-04447-1 | stats | Q | HOLDS | T2 | Table 6 River q-statistic p=0.148/0.517 yet abstract lists river systems as significant. Abstract overstatement of one factor; the main geodetector ranking stands. |
| 11 | 10.3389/fsoc.2023.1304093 | ghost cite | QC | HOLDS | T1 | Crossref lists all 36 items in J. Adolesc. Res. vol. 30; none matches Brown & Smith (2015) or pp. 245-274 (issue 2 has 244-267 "Coping With Confinement"). A non-existent reference in a background sentence. |
| 12 | 10.3389/fpsyg.2023.1181712 | source | QC | HOLDS | T1 | Crossref: 10.2139/ssrn.4359405 = McGee "Is Chat GPT biased against conservatives?". Survey percentages attributed to it. Review/background claim. (Study.com origin of the numbers not independently re-checked.) |
| 13 | 10.3389/fpsyg.2023.1181712 | source | Q | HOLDS | T1 | Reference entry (Bai, Kadavath, Kundu, Askell, Kernion, Jones 2022) is the Constitutional AI paper; cited for AI checking experimental data and helping publish papers. Background claim. |
| 14 | 10.3389/fsoc.2023.1273371 | source | QC | HOLDS | T1 | Crossref: 10.22514/sv.2021.080 = COVID-19 vaccination in Morocco (Signa Vitae), cited for UAE newspaper counts. Background. |
| 15 | 10.1057/s41599-024-02806-y | source | QK | HOLDS | T1 | Paper attributes to Searle (1980) a soul-based, non-material view of thinking; "Minds, brains, and programs" argues intentionality is a causal product of brains (biological naturalism). A mischaracterised premise in a conceptual legal essay; its legal-personhood argument does not depend on Searle. |
| 16 | 10.3390/rel15030290 | source | Q | HOLDS_WEAK | T1 | Brown (2020) on AI property/legal personhood cited for AI lacking cultural context in religious interpretation. A loose/tangential citation; "misrepresentation" is a strong label for it. |
| 17 | 10.3390/rel15030290 | source | Q | HOLDS_WEAK | T1 | Vishwanatha et al. 2023 (AIM-AHEAD health-equity listening sessions) cited for virtual spiritual companions expanding outreach. Tangential support rather than inversion. |
| 18 | 10.3389/fpsyg.2024.1455015 | source | QC | HOLDS | T1 | Crossref: 10.1038/s41558-023-01785-3 = Arctic soil methane sink (Nature Climate Change), cited for generative AI enhancing creative cognition. Background. |
| 19 | 10.3389/fpsyg.2023.1298361 | stats | QS | HOLDS_FRAMING_OVERSTATED | T1 | Table 3 is internally inconsistent, but every other SE in the standardized model is 0.03-0.06; SFVA SE=0.32 is almost certainly a typo for 0.03 (then p<1e-5, matching the printed p<.001 and the prose). The same effect is independently significant in Table 2 (beta=-0.23, SE=.03). Gender is a covariate. A table-typesetting slip, not a two-way significance flip of the main result. |
| 20 | 10.1057/s41599-024-04064-4 | stats | QS | HOLDS_FRAMING_OVERSTATED | T1 | beta/SE = 0.103/0.026 = 3.96 (p~7e-5), so beta, SE and printed p=0.035 all say "significant"; only the printed t=1.848 disagrees. The ledger reads the t as correct and the effect as non-significant; the more parsimonious reading is a mistyped t. Conclusion direction likely unaffected. |
| 21 | 10.3390/rel16080999 | stats | QS | HOLDS | T2 | rho=0.146, n=133 -> p=0.094 (recomputed) vs printed 0.024; one of 12 "significant areas" becomes 11. Minor secondary count. |
| 22 | 10.1057/s41599-023-01662-6 | source | Q | HOLDS | T1 | Reference: Khwaja et al. 2018 = preliminary EIA of CPEC road construction, cited for employee extrinsic motivation. Discussion citation. |
| 23 | 10.1057/s41599-023-01662-6 | source | Q | HOLDS | T1 | Reference: Toth et al. 2000 = narratives of maltreated preschoolers, cited for administrators motivating teachers. Background. |
| 24 | 10.1057/s41599-023-01662-6 | source | QC | HOLDS | T1 | Crossref: Tan-Mullins = Chinese CSR in East Africa (J. Contemp. China), cited for job promotion/rotation measures. Background. |
| 25 | 10.1057/s41599-023-02367-6 | source | QK | HOLDS | T1 | Paper says Redfield conceded flu cases may have been misdiagnosed as COVID-19; his March 2020 House testimony said the reverse (some deaths attributed to influenza were later found to be COVID-19). A factual slip in background and caption; the discourse-analysis thesis is unaffected. |
| 26 | 10.3390/rel15030290 | source | Q | HOLDS_WEAK | T1 | Dingler et al. 2021 (conversational agents in digital health) cited for AI replicating spiritual-leader interactions: an analogical stretch rather than a reversal. |
| 27 | 10.3390/rel15111383 | source | Q | PARTIAL_UNVERIFIED | T1 | Reference list confirms Ghazali 2000 = The Incoherence of the Philosophers while the quote is from al-Munqidh. The 1980 translation's pagination could not be checked without the print edition, and the 2000 cite may be a parallel-text pointer. Page-reference slip at most. |
| 28 | 10.1057/s41599-024-03251-7 | source | QK | HOLDS | T1 | Xie Bi (950-1012) is Northern Song; text calls him Tang. A historical attribution slip in a soundscape study; Ming-table placement not re-checked. |
| 29 | 10.3390/rel15111383 | source | QC | HOLDS | T1 | Open Library: Prophecy in Islam editions run 118-120 pp (median), so p. 302 cannot exist. Page-number slip. |

### 5. Research/009 spot check (1,000-paper psych audit)
The headline is "298 broke under basic math and source checks, zero are retracted". By category: 151 internal data/N contradictions, 119 statistical decision errors, and 31 others. I checked 7 findings against the PMC full text: the headline teen-suicide case (#5), the top-ranked #1, and five drawn by a seeded random sample. **7/7 hold.** Tiers: **T1 2 · T2 4 · T3 0 · TU 1.**

- **#5 (European Psychiatry 2025).** The "same patient numbers twice" is real: Table 1 prints 14 (26) / 4 (9) on both the "Family suicide history" and "Bullied" rows, with different χ²/p values. Other χ²/p pairs in that table also disagree. This looks more like a copied counts cell than one dataset analysed twice. Bullying is a secondary abstract claim; the paper's thesis is about insomnia and depression.
- **"Zero are retracted"** is accurate but not a fair yardstick. Most Tier 1–2 errors would call for a correction, not a retraction.

### 6. Constructive takeaways for Simmons
1. The detection is good. 0 false positives in 29 is a strong result and deserves to be said plainly.
2. Add an impact tier to each ledger row (cosmetic / secondary / primary / unassessable), and headline the primary-conclusion count next to the any-error count: here, 1–2 of 100 next to 20 of 100.
3. When β, SE, t and p disagree, report which single edit would reconcile them (e.g. SE 0.32 → 0.03) before calling it a significance flip.
4. Keep the "30%" tied to the 1,000-paper psychology audit, and use "errors" rather than "lied". The ledger already does both.
5. Give recall a number as well as precision: adjudicate a random sample of the 124 unreviewed flags, and have a blinded human review a random sample of unflagged papers.

---

## Study 2: @melissa, rtrd.dev/duped/alz/

### 1. Fetch
`https://rtrd.dev/duped/alz/` returned a clean HTTP 200 (a copy is in `raw/melissa/`). The original figures came from the public PMC open-access bucket, because the PMC oa.fcgi endpoint now returns 404. Europe PMC returned 503 for searches by DOI; searches by PMCID worked.

### 2. Headline vs data
- **8 cases, 12 image pairs, 12 papers.** 4 cases are within one paper (12-15 batch) and 4 are across two papers (12-14 batch). 7 pairs are western-blot strips and 5 are microscopy. 3 are mirrored and 1 is stretched (she reports it). We found an unreported vertical stretch in 2 more.
- **No denominator.** The page does not say how many papers were screened, so no rate can be inferred, and it does not claim one. It notes Casey Handmer's separate result (17 of 200 top Alzheimer's groups) as context.
- **The framing is careful.** It cites Handmer's disclaimer, says "the innocent case is probably just something like sloppy file management", and says only the lab files can settle it.
- **Cost claim.** "~$1.08, 1 h 11 min" for the first batch of 4 is self-reported and can't be checked.

### 3. Independent verification (all 12 pairs)
Each pair was re-cropped from the original PDF figures. The same alignment search (translation, flips, 180° rotation, anisotropic scale) was run on the claimed pair and on 2–27 unclaimed panels of the same type as controls. Blots are also reported with each row's mean removed, and microscopy after a high-pass filter. I opened three side-by-sides myself: the Braak 2018/2025 pair, the Heliyon GAPDH→IκB pair and the IJMS microglia pair. All three are visually unambiguous.

| Pair | Paper(s) | Relation | r (best) | Unrelated-panel control mean / max | Verdict | Tier |
|---|---|---|---|---|---|---|
| t_0 | PMC3790825 Fig 5 NeuN | partial overlap | 0.976 raw / 0.900 high-pass | 0.88/0.92 raw; 0.36/0.57 high-pass | CONFIRMED | T2 |
| g_0 | PMC10003411 Fig 2A d vs f | partial overlap | 0.873 | 0.21/0.25 | CONFIRMED | T2 |
| q_0 | PMC2453232 Fig 6B SOD vs tubulin | mirrored | 0.970 / 0.968 detr. | 0.85/0.93; 0.64/0.77 | CONFIRMED | T2 |
| q_1 | Fig 6B SOD vs syntaxin | same | 0.963 / 0.964 | same | CONFIRMED | T2 |
| q_2 | Fig 6A GαO vs 6B parvalbumin | same | 0.990 / 0.984 | 0.85/0.92; 0.65/0.79 | CONFIRMED | T2 |
| q_3 | Fig 6A SOD vs syntaxin | mirrored | 0.995 / 0.986 | 0.84/0.93; 0.67/0.81 | CONFIRMED | T2 |
| f_0 | PMC6545540 Fig 9A vs 9C β-actin | mirrored (dose order reversed) | 0.994 / 0.975 | 0.82/0.90; 0.45/0.67 | CONFIRMED | T2 |
| 1_0 | PMC6095209 3a vs PMC12102137 4c | same photo, ~2× scale | 0.828 | 0.25/0.45 | CONFIRMED | T2 |
| 1_1 | 2018 3b vs 2025 4d | same photo | 0.843 | 0.10/0.12 | CONFIRMED | T2 |
| 5_0 | PMC5342482 3A vs PMC6255868 5a | crop + ~1.44× aspect stretch | 0.981 | 0.14/0.17 | CONFIRMED | T2 |
| 3_1 | PMC9937980 3A GAPDH vs PMC10344752 8C IκB | same strip | 0.995 / 0.963 | 0.79/0.88; 0.48/0.74 | CONFIRMED | T2 |
| 2_2 | PMC7354664 10b p-GSK-3β vs PMC8721355 4A NEP | same strip | 0.995 / 0.994 | 0.67/0.87; 0.45/0.79 | CONFIRMED | T2 |

Extra checks:
- **J Adv Res Fig 4D p-GSK-3β = Fig 4A BACE-1 rotated 180°:** confirmed, r = 0.995.
- **October 2026 corrigendum (PMC13839435, doi:10.1016/j.jare.2026.09.014):** it exists and replaces only the Fig 4D β-actin, which matched Fig 4C. The NEP and 4D/4A overlaps persist in the corrected figure, as she says.
- **Correction status of the other 11 papers:** no correction, retraction or EoC in Crossref, Europe PMC or PMC. **Not checked:** PubPeer and Retraction Watch, so her "no PubPeer entry" statements are not independently confirmed here.

Description accuracy: panels, labels, donor ages and sexes, regions and section thickness are all right. Minor points:
- In 3_1, "part of drug result" overstates the July strip's role: it is the total-IκB reference, and the quantified endpoint is p-IκB/GAPDH.
- 2_2 is called a "2022 paper"; it was published online 2021-03-31, with the issue dated January 2022.
- 3_1 and 2_2 have vertical stretches she doesn't mention.
- Our r values are a few hundredths lower in places because we worked from the PDF images and different crops.

### 4. Conclusion-impact pyramid (@melissa, 12 pairs / 8 cases)

| Tier | Pairs | Cases |
|---|---|---|
| TIER_1 | 0 | 0 |
| TIER_2 | 12 | 8 |
| TIER_3 | 0 | 0 |
| TIER_U | 0 | 0 |

Why Tier 2 throughout: each panel is a representative image, a loading control, or a validation or mechanistic blot. In each paper, the headline result also rests on other experiments or on separate quantification:
- Fig 2C counts (IJMS).
- iTRAQ itself (PLoS ONE 2008).
- HT-22 and primary-cell data (IJNP 2019).
- Aβ bar charts (Oncotarget/Sci Rep).

That said, several pairs sit closer to the T2/T3 border than the Simmons Tier 2s:
- **2_2** is a *quantified* drug-effect blot in both papers.
- In **3_1**, the February strip is the denominator of a quantified ratio.
- In **1_0/1_1**, the 2025 photos are the illustration of the entorhinal stage the paper describes.

Image overlaps also differ in kind from a citation slip. They question what a published panel shows, and only the original files can say whether any underlying numbers change. "Main conclusion intact" here means "rests on other evidence too", not "cleared".

### 5. Constructive takeaways for @melissa
1. The finds are solid. 12/12 confirmed independently, with controls, is about as good as screening gets.
2. Report a baseline r next to each match: the same search run on unrelated strips or panels of the same figure. Raw r for unrelated blots is already 0.8–0.9, so 0.99 on its own reads stronger than it is.
3. Note transformations beyond mirroring (anisotropic stretch in 3_1 and 2_2).
4. Label each panel's role (representative, loading control, quantified endpoint). That makes the impact legible to readers and to editors.

---

## X reply ideas (drafts only, for Ricardo)
Paper-cut with ricardo-voice. xlint `--reply` PASS. The source lines are in `drafts/x_reply_ideas.md.cuts`. VOICE.md (11-28) says reply posting is paused until he approves samples, so none of these is queued.

1. To @drjoshcsimmons: *I re-checked your 29 against the papers and they hold up. But just curious how many of the 20 change a main result. I counted 1, maybe 2.*
2. To @drjoshcsimmons, follow-up only if he engages: *I think the error in finding 19 is the SE (0.32, every other row is 0.03). I think it's a real slip, but I don't think the result flips.*
3. To @melissa: *Thanks for flagging these. I checked all 12 pairs against the PMC figures and they're real ones. Do you have a baseline r for unrelated blot strips?*

## Limits of this audit
- Tier calls are one reviewer's judgment from the published text and figures. I have no raw data.
- Simmons #25 (Redfield testimony), #15 (Searle) and #28 (Xie Bi's dates) were checked against well-known public record, not re-fetched primary sources.
- I did not see the tweets themselves.
- Research/009 was spot-checked (7 of 301), not fully audited.

## Files
- `summary.json`: all counts, per-finding and per-pair verdicts and tiers.
- `raw/simmons/`: site HTML, both ledgers, full texts (`ft/`, `ft_psych/`), `verdicts.json`, `stats_recompute.json`.
- `raw/melissa/`: page copy, `verify/` (JSON, report, side-by-side PNGs), `dl/` figures.
- `raw/crossref/checks.json`: cited-DOI titles and the J. Adolesc. Res. vol. 30 listing.
- `scripts/`: every script used. Run with `python3 -I`; stats via `uv run --with scipy`; images via `.venv`.
- `drafts/`: X reply ideas and their cuts file.

# Referee report R1 (Codex CLI, gpt-6.3-astra, reasoning effort high, clean-room)

Two parts. Part 1 ran blind to sponsor: one fresh read-only process per packet, given only the rubric, the final category,
the two unlabelled ratings (sponsor guesses removed) and the blinded packet (`prompts/referee_part1_prompt.md`,
`code/referee_part1.py`). Part 2 audited the finished lane read-only (`prompts/referee_part2_prompt.md`). Both outputs are
reproduced below without edits except this header and the Part 1 table layout. Pairs are named only by packet ID.

## Part 1: blind re-grade of every pair with a final discrepancy grade (22 pairs)

Confirmed 20, disputed 2; reading errors flagged in individual ratings: 6.

| Packet | Final | Referee | Verdict | Reading error in a rating | Referee reason |
|---|---|---|---|---|---|
| P012 | 3 | 3 | confirm | yes | The main report omits registered two-week calcium consumption, hypocalcemia symptom counts and severity. The reported PTH rates agree in direction and significance. Rating 2 misreads the footnote: the excluded patient was additional to the listed 30 CND patients. The percentages imply 29 analyzed, but the footnote does not establish that denominator. |
| P016 | 3 | 3 | confirm | yes | The analyzed N difference exceeds the 10% threshold, independently establishing category 3. Rating 2 incorrectly treats an unreported CR count as zero, so its registry ORR of 15.4% and 4.6 percentage-point discrepancy are unsupported. No conclusion-changing conflict is established. |
| P020 | 3 | 3 | confirm | no | Both 200 mg/m2 arms differ by 25% in analyzed N, exceeding the 10% threshold. Registry completion counts match the paper, but primary analyzed counts differ. Toxicity findings agree. The isolated mortality discrepancy does not establish a conflicting headline safety conclusion. |
| P021 | 3 | 3 | confirm | no | The main paper adds INH pharmacokinetics as primary and omits numerical results for registered RPT absorption and distribution parameters. Trimester clearance is discussed qualitatively. The metabolite clearance and PK sample-size differences are below 10%. Maternal safety results agree, with no conflicting headline conclusion. |
| P025 | 3 | 3 | confirm | no | The paper omits the tablet cohort (9 treated, 8 evaluable). Even restricting comparison to shared cohorts, cohort 2b has one registry responder versus two in the paper, exceeding the material count threshold. The paper also omits the aggregate any-AE result (registry 64/64). No comparative significance or headline conclusion conflicts. |
| P030 | 3 | 3 | confirm | no | The main report omits separately registered primary safety outcomes, including ECG abnormalities and dipstick urinalysis. This meets category 3. The dose-dependent haemoglobin and platelet declines support the paper's safety conclusion. No formal safety tests were performed. |
| P033 | 3 | 3 | confirm | no | The registry's active-dose cytokine means and SDs reproduce the paper's exploratory between-group estimates and p-values. The placebo IL-1β change alone exceeds the materiality threshold. Between-group effect directions agree, the registry provides no comparative significance tests, and the headline conclusions remain consistent. |
| P039 | 3 | 3 | confirm | no | The 90-day mRS intervention N increases by 11.1%, meeting the materiality threshold. Placebo mRS 0–1 differs by 5.7 percentage points and mRS <3 by 2.9 points. The paper describes imputation. Effect directions and the safety headline remain consistent. Registry significance cannot be directly verified. |
| P042 | 3 | 3 | confirm | yes | Rating 1 misstates the registry threshold as ≥3 when it says >3. The paper uses ≥3. Summing the registry grade rows also yields an IMRT discrepancy of 2.17 percentage points, assuming distinct participants. The no-benefit conclusion remains consistent. The registry reports no comparative significance tests. |
| P043 | 3 | 3 | confirm | no | The registry separately counts participants with DLTs and DLT events. The paper explicitly reports six DLTs, 50% fewer than the registry's 12. Interpreting six as a participant count is speculative. This material discrepancy leaves the efficacy direction and headline safety conclusions unchanged. |
| P048 | 3 | 3 | confirm | no | Combination [INTERVENTION 1] dose interruptions are a registered primary safety result. The registry totals 2+2+1+4=9/16 versus 3/16 in the paper, exceeding the materiality threshold. The overall toxicity conclusion remains consistent. Rating 1 overlooked this discrepancy. |
| P060 | 3 | 3 | confirm | yes | The main report omits the registered hepatic test outcome and all-cause safety totals. Treatment-related counts are a narrower measure and do not establish a contradictory safety conclusion. Rating 2 incorrectly sums registry AE participants as 78 instead of 82. The error does not change category 3. |
| P073 | 3 | 3 | confirm | yes | The main paper pools unsolicited AEs across doses, omitting the two separately registered 28-day primary results. This warrants category 3 despite consistent safety conclusions. Rating 1 overlooked the dose-two systemic placebo denominator of 188, using 187 for both outcomes. All solicited denominator differences remain below 10%. |
| P076 | 3 | 3 | confirm | no | The registry lists three separate primary outcomes. The paper designates their averaged z-score composite as primary and the individual components as secondary. The composite is absent from the registry, meeting the outcome-switch criterion. Component values agree within rounding, with no conflicting efficacy conclusion. |
| P078 | 3 | 3 | confirm | no | The registry reports median PFS over approximately 71 months, while the paper designates the 2-year PFS rate as primary. The registry median and CI exactly match the paper’s follow-up duration and CI, although median PFS was not reached. This is a material mismatch without a demonstrated change in conclusion. |
| P079 | 3 | 3 | confirm | no | The main report omits the registered 12-week CR/PR comparison by SUVmax group. Its Fisher test includes stable disease, and the abstract highlights exploratory PFS. Identical reported p-values do not establish endpoint equivalence. The direction is broadly consistent, with no demonstrated conclusion-changing conflict. |
| P087 | 3 | 3 | confirm | no | The active-arm analyzed N differs by 11.1% relative to the paper's primary analysis, exceeding the materiality threshold. The paper includes partially observed outcomes in its model. Arm means and effect direction agree, and the registry supports the headline conclusion. The paper's internal mean-difference inconsistency does not change the verdict. |
| P093 | 3 | 2 | dispute | yes | Both ratings compare registry cycle-3 observations with the paper's overall repeated-measures analysis population. The paper gives no cycle-3-specific Ns, so the apparent 11.4% difference cannot establish a material mismatch. Treatment discontinuation is demoted to an additional safety endpoint, with matching arm percentages. Effect directions agree. |
| P096 | 3 | 3 | confirm | no | The paper reports the planned final analysis of Cohort A. Both primary outcomes and responder counts match. The registry uses 22 evaluable patients for rechallenge while the paper uses 29 intention-to-treat patients. The analyzed N differs by over 10% and the response rate by 16.5 percentage points. The efficacy and safety conclusions remain consistent. |
| P102 | 3 | 4 | dispute | no | Abdominal TAT is explicitly primary. Its registry 95% CI includes zero while the paper’s excludes zero. The rubric explicitly assigns category 4 to this discrepancy despite matching p-values and a likely registry sign error. The trunk fat discrepancy independently meets category 3, but the most severe applicable category prevails. |
| P107 | 3 | 3 | confirm | no | The paper omits the registered safety result for the first six participants through 30 days after treatment. Its Phase I DLT assessment ends at cycle 2, and its cohort-wide event counts cannot establish the registered participant count. Organ preservation agrees, with no conflicting headline conclusion. |
| P108 | 3 | 3 | confirm | no | The main paper explicitly designates PFS as primary, whereas the sole registry primary is treatment withdrawal due to adverse events through week 22. This is a primary outcome switch. No comparable effect or significance result establishes a conclusion-changing conflict. |

## Part 2: audit of the finished study

# Independent referee report — R1, part 2

**Recommendation: Major revisions to interpretation and reporting. The frozen primary analysis is reproducible.**

The principal numerical finding survives independent recomputation. The observed difference in material mismatch rates is −16.7 percentage points, with a two-sided Fisher exact p-value of 0.0321. However, substantial differences in trial composition, failed sponsor-type blinding, uncertain article linkage and two disputed grades limit the conclusions that can be drawn.

All checks were performed locally and read-only. I independently calculated the statistics from the underlying records without executing or importing `code/analyze.py`. I did not modify any study files.

## 1. Arithmetic

### 1.1 Main analysis — PASS

The final-category file and audit key contain 120 unique, mutually matching packet IDs. Each stratum contains exactly 60 pairs.

| Final category | Industry | Academic/NIH |
|---|---:|---:|
| 1. Clean match | 25 | 14 |
| 2. Harmless reporting slip | 4 | 8 |
| 3. Material mismatch | 6 | 16 |
| 4. Conclusion-changing mismatch | 0 | 0 |
| 5. Unassessable | 25 | 22 |
| **Total** | **60** | **60** |

All counts agree with `results/summary.json`, the report and the figure data.

The following estimates were independently calculated. Differences are Industry minus Academic/NIH, expressed in percentage points.

| Analysis | Industry | Academic/NIH | Difference | Newcombe 95% CI | Fisher p |
|---|---:|---:|---:|---:|---:|
| P1 | 6/60 | 16/60 | −16.67 | −30.11 to −2.74 | 0.032103 |
| S1 | 0/60 | 0/60 | 0.00 | −6.02 to 6.02 | 1.000000 |
| S2 | 6/35 | 16/38 | −24.96 | −43.08 to −3.88 | 0.023913 |
| S5 | 8/60 | 20/60 | −20.00 | −34.15 to −4.84 | 0.016627 |
| S6, Rater A | 4/60 | 17/60 | −21.67 | −34.74 to −8.17 | 0.003198 |
| S6, Rater B | 7/60 | 18/60 | −18.33 | −32.16 to −3.75 | 0.023327 |
| S8 | 6/60 | 13/42 | −20.95 | −36.94 to −5.33 | 0.009958 |

All estimates and tests match the JSON at numerical precision and the report at its displayed precision.

### 1.2 Proportion confidence intervals — PASS

Independently calculated 95% intervals, expressed as percentages.

| Analysis | Industry Wilson | Industry exact | Academic Wilson | Academic exact |
|---|---:|---:|---:|---:|
| P1 | 4.66–20.15 | 3.76–20.51 | 17.13–39.01 | 16.07–39.66 |
| S1 | 0–6.02 | 0–5.96 | 0–6.02 | 0–5.96 |
| S2 | 8.10–32.68 | 6.56–33.65 | 27.85–57.81 | 26.31–59.18 |
| S5 | 6.91–24.17 | 5.94–24.59 | 22.73–45.94 | 21.69–46.69 |
| S6, Rater A | 2.62–15.93 | 1.85–16.20 | 18.51–40.77 | 17.45–41.44 |
| S6, Rater B | 5.77–22.18 | 4.82–22.57 | 19.90–42.51 | 18.84–43.21 |
| S8 | 4.66–20.15 | 3.76–20.51 | 19.07–46.03 | 17.62–47.09 |

The Clopper–Pearson and Wilson intervals also reproduce for every cell of the five-category distribution.

Using 10,000 replicates and the frozen seed, I reproduced the reported bootstrap intervals and permutation probabilities for the principal and sensitivity endpoints.

- P1 stratified bootstrap 95% CI is −30.00 to −3.33 percentage points.
- P1 permutation p is 0.032397.
- S3 chi-square statistic is 9.172841, with permutation p of 0.024898.

The zero-event bootstrap intervals for S1 are mechanically degenerate. The report appropriately uses Wilson uncertainty for its approximately 6% upper bound.

### 1.3 Agreement — PASS, with a reporting omission

I reconstructed the following confusion matrix directly from the two sets of original ratings.

| Rater A \ Rater B | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| 1 | 31 | 1 | 2 | 0 | 1 |
| 2 | 5 | 9 | 5 | 1 | 0 |
| 3 | 2 | 0 | 17 | 0 | 2 |
| 4 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 44 |

| Measure | Independent result | Bootstrap 95% CI |
|---|---:|---:|
| Five-category raw agreement | 101/120 = 84.17% | 77.50–90.00% |
| Five-category Cohen's kappa | 0.778598 | 0.686829–0.860406 |
| Binary raw agreement | 108/120 = 90.00% | 84.17–95.00% |
| Binary Cohen's kappa | 0.677852 | 0.490191–0.830928 |

The reported values reproduce. The frozen S4 specification calls for bootstrap uncertainty around agreement. The JSON supplies the kappa intervals but omits the raw-agreement intervals.

### 1.4 Registry side metric — PASS for R1 and R2

I reconstructed submission delays from the underlying dates, applying the frozen month-end convention and checking the cutoff explicitly.

The downloaded cohort contains 17,277 records. Eight month-only completion dates fall beyond the eligibility boundary after month-end imputation, leaving 17,269 unique eligible records.

| Subset | Endpoint | Industry | Academic/NIH | Difference, pp | Newcombe 95% CI, pp |
|---|---|---:|---:|---:|---:|
| All | R1 | 2,746/8,019 = 34.24% | 1,963/9,250 = 21.22% | +13.02 | +11.69 to +14.35 |
| All | R2 | 5,243/8,019 = 65.38% | 3,861/9,250 = 41.74% | +23.64 | +22.19 to +25.08 |
| FDA-regulated drug | R1 | 2,203/4,992 = 44.13% | 1,411/3,008 = 46.91% | −2.78 | −5.03 to −0.53 |
| FDA-regulated drug | R2 | 4,280/4,992 = 85.74% | 2,616/3,008 = 86.97% | −1.23 | −2.76 to +0.33 |

The associated Fisher probabilities reproduce, including 0.015885 for FDA-subset R1 and 0.123856 for FDA-subset R2.

I also verified the remaining six subset blocks, their proportion intervals, differences, Fisher tests, log-rank statistics, the exploratory logistic coefficients and the plotted cumulative percentages. Both keyword flags reproduce from the registry intervention records and frozen configuration.

### 1.5 Registry timing — ISSUE

There are **77 first-submission dates preceding primary completion**, comprising 39 Industry and 38 Academic/NIH records. The most negative recorded delays exceed five years. Only six of these 77 involve month-only completion dates.

The implementation counts all negative delays as R1 successes and resets them to day zero for survival analysis. This convention is absent from the report and is consequential for interpreting the endpoint.

An independent sensitivity requiring a recorded delay of 0–365 days gives the following results, retaining the original denominators.

| Subset | Industry | Academic/NIH | Difference |
|---|---:|---:|---:|
| All | 33.76% | 20.81% | +12.95 pp |
| FDA-regulated drug | 43.55% | 46.34% | −2.79 pp |

The substantive comparison is robust to this sensitivity.

Four records also have a recorded first submission later than their recorded first posting. These require a data-quality note.

There is one minor Kaplan–Meier boundary discrepancy. In the Industry FDA subset, exactly 2,496 of 4,992 trials have submitted by day 422, before any censoring. The conventional first time at which survival reaches or falls below 0.5 is therefore **422 days**. The installed survival library returns 423 because its floating-point survival estimate at day 422 is 0.5000000000000004. The published value reproduces the library output. The one-day discrepancy has no substantive effect.

### 1.6 Other reported numbers — PASS, with qualifications

I verified the linkage counts, phase distributions, enrollment medians and quartiles, randomization shares, publication lags, collaborator restriction, explanation tallies, packet-cue frequencies, phase-stratified tables and adjusted models.

The underlying Industry enrollment median is 217.5, appropriately rounded to 218.

The post hoc adjusted odds ratio is 0.495074, with 95% CI 0.162711–1.506344. The phase-stratified odds ratio is 0.554662, with 95% CI 0.198810–1.547458.

The report's claim about six systematic false-positive flag matches has a corresponding six-record suffix match in the data. The classification of that term as a false positive is a manual judgment without an independently verifiable validation record in the supplied outputs.

## 2. Freeze integrity — PASS, with documentation qualifications

All four frozen inputs have the expected SHA-256 digests.

| File | SHA-256 verification |
|---|---|
| `PROTOCOL_FROZEN.md` | PASS |
| `prompts/rater_prompt.md` | PASS |
| `prompts/adjudicator_prompt.md` | PASS |
| `config/study_config.json` | PASS |

I additionally reconstructed the aggregate run-record hashes.

| Run record | Files | Result |
|---|---:|---|
| Packet-build code | 10 | Explained difference in one file |
| Blinded packets | 120 | PASS |
| Original ratings | 240 | PASS |
| Adjudications and final categories | 39 | PASS |

The sole code difference is `code/run_raters.sh`. Removing exactly the two high-effort options introduced by A2 restores its recorded packet-build hash. This is consistent with the documented amendment.

All three amendments are dated and provide reasons and expected effects.

- **A1** changes packet rendering and redaction before rating. It plausibly improves blinding, although redaction changes can also remove relevant contextual information.
- **A2** changes effort settings and discards the partial runs. The abandoned directory contains 47 and 30 completed rating files, consistent with the amendment.
- **A3** adds explicitly post hoc analyses. It leaves the frozen primary analysis intact.

I found no amendment changing the cohort definition, category definitions, adjudication order or primary test.

The seeded selection order, the 400-pair caps, the first 60 audited pairs per stratum, the packet assignment and article uniqueness all reproduce.

Two qualifications remain.

First, the local manifest provides evidence of internal consistency. It cannot independently establish the historical timing of preregistration or the absence of earlier inspection. The report should describe the protocol as locally frozen unless an independent registration record exists.

Second, the report says the partial runs were discarded unread. A2 explicitly records one opened rating and inspection of transcript headers and token counts. The report should preserve that qualification.

## 3. Adjudication rule — PASS

I checked all 240 original rating files and all 38 adjudication files against their raw outputs and the final-category records.

| Route | Count |
|---|---:|
| Original raters agreed | 101 |
| Adjudicators agreed | 9 |
| Least-claim tie-break | 10 |
| Missing or single adjudicator | 0 |
| Incorrect final category | 0 |
| Incorrect severe-tie sensitivity category | 0 |

Every final category follows the frozen order `5 < 1 < 2 < 3 < 4`. All ten unresolved disagreements also have the correct severe alternative.

The available transcripts for 120 original Codex ratings and 19 Codex adjudications show the specified high-effort setting and no detected shell-command execution.

**Mechanical compliance with adjudication is established. The substantive accuracy of individual grades remains a separate question.**

### Blind referee re-grades — ISSUE

All 22 final mismatch pairs have completed blind referee records.

- 20 confirmed the final category.
- 2 disputed the final category.
- 6 recorded a reading error, including 5 where the final category was nevertheless confirmed.

The two disputes warrant explicit treatment.

| Packet | Frozen final | Blind referee | Assessment |
|---|---:|---:|---|
| P093 | 3 | 2 | The comparison uses an outcome-specific analyzed count on one side and a broader analysis population on the other. The claimed 11.4% discrepancy does not establish a like-for-like count difference. |
| P102 | 3 | 4 | One reported confidence interval includes zero and the other excludes zero. Both reported p-values agree. The frozen rubric explicitly treats this interval conflict as category 4. |

I independently checked the relevant numerical passages in both packets.

For P093, the registry arm count is 79 and the broader paper analysis population gives 88 for the corresponding arm. The paper does not establish an equivalent outcome-specific denominator. I agree that the numerical basis for the material grade is insufficient.

For P102, the reported 95% upper limits are +34.26 and −34.26. Both sides report the same point estimate and p-value. A sign-entry error is plausible. Nevertheless, the written category-4 criterion explicitly includes this confidence-interval disagreement. The least-claim rule correctly produced category 3 from the adjudicators' disagreement.

The other reading-error flags concern P012, P016, P042, P060 and P073. Their blind referee grades remain category 3.

A sensitivity incorporating both disputed referee grades would produce:

| Analysis | Industry | Academic/NIH | Difference | Fisher p |
|---|---:|---:|---:|---:|
| P1 | 5/60 | 16/60 | −18.33 pp | 0.014846 |
| S1 | 0/60 | 1/60 | −1.67 pp | 1.000000 |

The corresponding P1 Newcombe interval is −31.55 to −4.71 percentage points.

These results should be presented alongside the frozen analysis. Any formal category correction requires the amendment process specified in section 12.

## 4. Blinding integrity — ISSUE

### 4.1 Independent residual-identifier screening

I screened **all 120 packets** using independent regular expressions, the audit key, source metadata and the configured company list.

Counts below distinguish literal hits from confirmed identifying disclosures.

| Screen | Packets with hits | Occurrences |
|---|---:|---:|
| Registration-number patterns | 0 | 0 |
| Digital article identifier patterns | 0 | 0 |
| Publication database identifier patterns | 0 | 0 |
| Explicit web links with scheme or standard prefix | 0 | 0 |
| Email-address patterns | 0 | 0 |
| Company list, case-sensitive | 0 | 0 |
| Company list, case-insensitive | 4 | 12 |
| Own lead sponsor or collaborator, exact | 0 | 0 |
| Any audited lead sponsor, exact | 2 | 2 |
| Own journal, exact | 0 | 0 |
| Any audited multiword journal, exact | 0 | 0 |
| Any audited journal, including ambiguous single words, case-insensitive | 97 | 890 |
| Bare domain-like strings | 48 | 85 |
| Bare domain-like strings excluding the registry domain | 8 | 21 |
| Own full author name | 0 | 0 |
| Own qualifying author surname, case-sensitive | 0 | 0 |

The cross-packet sponsor hits occur in scale or criteria contexts. The broad journal search has extensive ordinary-word collisions. The case-insensitive company hits include analytical or software contexts. These counts should not be interpreted as confirmed disclosures of the lead sponsor.

The builder's own `private/blinding_scan.json` reports zero initial residual hits, zero repairs and zero final hits. My exact own-pair sponsor and journal checks support that narrower result.

The broader scan demonstrates that the report's unrestricted assertion of identity blinding is too strong.

### 4.2 Sponsor-type inference

| Rater | Named guesses | Correct | Cannot tell | Exact binomial p |
|---|---:|---:|---:|---:|
| A | 118 | 118 | 2 | 6.02 × 10⁻³⁶ |
| B | 85 | 85 | 35 | 5.17 × 10⁻²⁶ |

These values reproduce from the raw ratings and independently joined sponsor key.

The report deserves credit for clearly disclosing the failure near the beginning. Its subsequent reassurance is unsupported.

> “The rubric is numeric (thresholds on N, values and significance), and both raters found the same gap separately, which limits how far this could move the result.”

Both raters received the same packets, design descriptions and correlated cues. Both exercised judgment concerning comparability, omission, significance and assessability. Similar findings cannot quantify shared differential classification bias.

The sponsor question was included in the same prompt as the rating task. Its position at the end of the requested JSON does not establish when the model inferred sponsor type.

**Recommended replacement**

> Sponsor-type masking failed. Both raters could infer sponsor type from packet content, including design and reporting conventions. Because their judgments relied on the same information, agreement between their estimates cannot bound shared or differential classification bias. Its direction and magnitude remain unknown.

## 5. Privacy — PASS for existing public content, ISSUE for certification coverage

I independently inspected the report, all four public JSON files, the plotted data, the rendered figure and its embedded text metadata.

I found **no identifying disclosure** in the existing public study results.

I also performed a broader normalized search against the private registry and publication records. It found no exact publication or registration identifiers, full author names, complete titles or six-word title matches. The remaining short-name collisions were ordinary words or generic analytical terms.

The saved scan reports:

| Check | Result |
|---|---:|
| Files scanned | 8 |
| Identifier hits | 0 |
| Positive-control types | 14 |
| Positive-control types detected | 14 |
| Recorded pass | True |

I reproduced the scanner's identifier-set sizes and zero-hit result using its in-memory scanning functions. Independent in-memory controls also detected all eleven dictionary classes, including the class omitted from the saved positive control.

### Scanner limitations

The scanner is a useful safeguard, with several concrete coverage gaps.

1. `referee/` was empty at inspection. The saved scan cannot certify the eventual referee report or response.
2. The scanner deliberately excludes its own JSON output.
3. Only top-level Markdown files in `referee/` are scanned.
4. The case-sensitive single-word journal class lacks a dedicated saved positive control.
5. Sponsor dictionaries are built from matched records. They omit substantial parts of the registry cohorts.
6. Dictionary filters discard short and ordinary-word names. Intervention filtering can discard a complete name because it contains a generic control qualifier.
7. The PNG reader does not properly decompress compressed international-text chunks. The current PNG contains no text chunks, and visual inspection passed.
8. A combined positive-control document establishes detection by class. It does not establish sensitivity to case, spacing, punctuation, abbreviation or fragment variations.

Privacy certification should be repeated after the referee materials and all revisions are present.

## 6. Interpretation — ISSUE

### 6.1 Sponsor effect and trial mix

> “So the gap is real in this sample, but most of it goes with the kind of trial (phase, size, design), not demonstrably with the sponsor type itself.”

The raw difference is observed. The proportion explained by trial mix has not been established. Changes between adjusted and unadjusted odds ratios do not provide a valid decomposition of the risk difference.

There are only 22 events and four explanatory covariates in the adjusted model. The adjusted interval permits a substantial association in either direction. The phase-3 comparison includes a zero-event cell.

**Replacement**

> The observed mismatch rate was lower in the sampled Industry pairs. The strata differed substantially in phase, randomization and enrollment. Exploratory adjustment attenuated the estimated association, with considerable uncertainty. These data cannot separate sponsor-type differences from trial composition, selection or differential classification.

The corresponding concluding sentence in the post hoc results section should receive the same treatment.

### 6.2 Conclusion-changing discrepancies

> “In every mismatched pair the direction and the significance of the primary result agreed between registry and paper.”

This is directly contradicted by the rating records. For 18 of the 22 final mismatches, both original raters marked significance as unavailable or inapplicable. Only one had affirmative significance agreement from both original raters. P102 has an explicit disagreement.

**Replacement**

> No pair received a final category-4 grade under the frozen adjudication rule. Direction or statistical significance could not be compared in several pairs. One disputed pair had conflicting reported confidence intervals despite matching p-values, and the blind referee assigned it category 4.

### 6.3 Floor framing

> “These rates are floors.”

> “Rates are floors. Supplements, other papers on the same trial, and conference reports were not read.”

A lower bound on true prevalence would require assumptions about false positives, correct linkage and classification accuracy. The referee disputes demonstrate why these assumptions matter. Restriction to open-access articles also prevents population-wide lower-bound claims.

The conservative denominator does establish a minimum observed fraction under a particular accounting convention.

**Replacement**

> P1 is the proportion of all audited pairs classified as having a material or conclusion-changing discrepancy. Unassessable pairs contribute to the denominator without contributing events. Limited packet content may conceal discrepancies, while linkage and grading errors may introduce false positives. The observed rate is therefore an operational measure of detected discrepancies, with no established bound on true prevalence.

### 6.4 Unassessable pairs

> “It cuts the comparable sample to 35 and 38 pairs but affects both groups alike.”

The aggregate unassessable rates are fairly similar. Equal effects on selection bias do not follow.

The post hoc data show substantial variation with phase. Among Industry pairs, 19/35 with a phase-3 component were unassessable, compared with 6/25 without one. The corresponding Academic/NIH counts are 6/11 and 16/49.

**Replacement**

> Unassessability reduced the comparable samples to 35 and 38 pairs. Its frequency was similar overall but varied with trial characteristics. Differential selection of comparable reports remains possible, and its effect on the estimated difference is unknown.

### 6.5 Registry submission versus posting

> “Whatever the sponsor, only about one in five post results within a year.”

R1 measures the recorded first submission date. Posting is a different observable event.

This distinction is large in the available data. Using the recorded first posting date and the same upper-bound convention yields 595/8,019 and 698/9,250 within one year, approximately 7.4% and 7.5%.

**Replacement**

> In the generic-keyword subset, 18.2% of Industry-led trials and 20.5% of Academic/NIH-led trials had a recorded first results submission within 365 days under the study's date convention.

Use “submission” consistently throughout the side-metric results.

### 6.6 FDA subset and attribution of the overall gap

> “The gap disappears among FDA-regulated drug trials.”

The R1 difference reverses sign, and its Newcombe interval excludes zero.

> “The overall gap comes from Academic/NIH trials outside that group.”

This overlooks differences in subgroup composition and reporting within both strata.

The proportion with a positive FDA drug flag is 62.3% in Industry and 32.5% in Academic/NIH. Outside the positive-flag subset, the R1 rates are 17.9% and 8.8%. That complement includes both negative and missing flag values.

**Replacement**

> Within the registry's FDA-regulated-drug subset, the one-year submission difference reversed direction, at −2.8 percentage points (95% CI −5.0 to −0.5). The by-cutoff difference was −1.2 points (95% CI −2.8 to +0.3). The overall comparison reflects both different proportions of trials carrying this flag and different submission rates across the remaining records.

### 6.7 Legal applicability

> “Many Academic/NIH trials run outside the US, or are not FDA-regulated, and have no legal duty to post results here.”

The study did not determine legal applicability. The analysis does not establish that these trials lacked a reporting obligation.

**Replacement**

> Legal reporting obligations were not evaluated. The registry's FDA-regulated-drug field is an imperfect proxy, and a negative or missing value does not establish exemption. The observed submission rates cannot be interpreted as legal compliance rates.

### 6.8 Delay certifications

> “Industry filed a certification to delay results more often (16.2% vs. 2.1%), which shows as the step at 3 years in panel C.”

The stored measure is presence of a disposition submission date. It provides no independent determination of the filing's nature, approval or causal effect.

The observed association is plausible. Of 190 Industry submissions during days 1081–1096, 177 have the disposition marker. That remains descriptive evidence.

**Replacement**

> A recorded disposition submission date was present for 16.2% of Industry trials and 2.1% of Academic/NIH trials. The concentration of submissions near three years was associated with this marker. The study did not determine the filing outcome or establish causation.

### 6.9 Keyword flags

> “It marks trials testing only old generic drugs, including generic chemotherapy and anesthesia combinations.”

The frozen flag requires at least one matching term per qualifying intervention entry. An entry containing multiple active ingredients may qualify through a single listed term. The rule also permits certain other intervention types.

Among the 1,970 flagged records, 326 have combination-like syntax in a qualifying drug name, and 185 depend on an alias match for at least one qualifying drug. These counts are indicators of ambiguity, not measured false-positive rates.

The peptide flag also covers multiple intervention types and an imperfect suffix rule. Neither flag establishes a complete chemical or patent classification.

**Replacement**

> The generic-keyword proxy requires at least one qualifying drug intervention and a listed term in the name or aliases of every non-control drug intervention. It excludes specified non-control intervention types. It does not verify every ingredient, patent status, market availability or repurposing. The peptide-keyword proxy uses specified intervention types, listed terms and a suffix rule. Its sensitivity and specificity have not been established.

### 6.10 Generic-subset interaction

> “The Industry reporting advantage seen overall is absent in this subset.”

The R1 interval permits differences between −7.0 and +3.2 percentage points. Furthermore, R2 favors Industry by 11.35 percentage points in this subset.

**Replacement**

> In the generic-keyword subset, the one-year submission difference was −2.3 percentage points (95% CI −7.0 to +3.2). By the cutoff, the corresponding difference was +11.3 points (95% CI +4.8 to +17.8). The two endpoints describe different aspects of submission timing.

## 7. Additional hostile-referee checks

### 7.1 Selection and linkage — ISSUE

Only about one-third of the eligible registry records were successfully linked, and 47 of 120 audited links were unassessable.

The sample therefore represents the output of a specific deterministic linkage procedure. It does not establish discrepancy prevalence among all trials with published primary results, all completed trials, or all trials covered by any particular reporting requirement.

The publication date precedes recorded primary completion for 5 Industry and 15 Academic/NIH audited pairs. Fifteen of these 20 were ultimately unassessable. This reinforces concern about article selection or differing data cutoffs.

The eligibility and ranking implementation is deterministic. Determinism ensures reproducibility while leaving substantive linkage validity unresolved.

### 7.2 Fragility of the primary test — ISSUE

A single material-event classification change toward the null would remove nominal significance in the Fisher test.

| Hypothetical counts | Two-sided Fisher p |
|---|---:|
| Frozen 6/60 versus 16/60 | 0.03210 |
| 6/60 versus 15/60 | 0.05281 |
| 7/60 versus 16/60 | 0.06199 |

These are hypothetical sensitivity calculations. The actual two referee disputes move the P1 difference away from zero.

The primary result warrants particular care because uncertain classifications can change whether it crosses the conventional significance threshold.

### 7.3 Repeated sponsors — ISSUE

There are 46 distinct lead-sponsor names among the 60 audited pairs in each stratum. The largest observed cluster contains four pairs.

The frozen analysis assumes independent pairs. Shared sponsor reporting infrastructure could produce within-sponsor correlation. The consequence for uncertainty is unknown.

A cluster-resampling sensitivity would help assess this limitation. It should be clearly labeled post hoc.

### 7.4 Power statement — ISSUE

The frozen power claim is optimistic for the specified two-sided Fisher test.

I enumerated independent binomial outcomes for 60 trials per group and applied the two-sided Fisher rejection rule at 0.05.

| Underlying rates | Exact unconditional rejection probability |
|---|---:|
| 10% versus 30% | 73.0% |
| 15% versus 35% | 65.2% |
| 20% versus 40% | 60.0% |
| 30% versus 50% | 54.2% |

The statement in `results/summary.json` that approximately 20 percentage points provides approximately 80% power near the stated base rates should be corrected. Preserve the frozen original and document the correction separately.

### 7.5 Packet content and truncation — ISSUE

Seven audited records have more than six posted primary outcomes. Three of those seven received a material mismatch grade. The frozen six-outcome cap was applied as planned, but the report does not describe this limitation.

The packet builder also displays only the first two participant-flow periods. Six audited records have additional periods.

All 120 audited packets include design information and protocol-arm descriptions, which contribute to sponsor-type inference. None of the article sections triggered the recorded length-truncation rule.

### 7.6 Scope of blind referee review — ISSUE

The blind referee re-graded every positive mismatch and confirmed 20/22. This is useful evidence about positive classifications.

Because the review was restricted to positive or potentially conclusion-changing grades, it cannot estimate false negatives among clean, harmless or unassessable pairs. The referee also saw the proposed final category and the prior ratings, introducing potential anchoring.

The validation evidence should be described accordingly.

### 7.7 Additional implementation and figure details — ISSUE

- The frozen protocol specifies full main-cohort records. The actual initial download uses selected fields, followed by full retrieval for the audit sample. I found no resulting cohort discrepancy.
- The report implies that panel C shows both the full cohort and FDA-subset curves. It contains only the full-cohort curves.
- The report's eligibility description omits some details of the linkage procedure, including derived references and the final numerical tie-break.
- The positive control is comprehensive for its listed classes but does not validate the eventual referee materials.

## Overall judgment

The study provides a reproducible descriptive contrast in how frequently its rating procedure classified linked registry–article pairs as materially discrepant. Its strengths include deterministic sampling, a frozen rubric, complete original ratings, independently reproducible statistical calculations and transparent disclosure of several important limitations.

The strongest numerical finding is supported as a description of the audited sample. Evidence concerning sponsor-specific reporting quality, causal explanations, actual legal obligations and underlying discrepancy prevalence is materially weaker.

The primary analysis should remain visible and unchanged pending formal resolution of the referee disputes.

## Required edits

1. **`CTGOV_VS_PAPER_REPORT.md` — Unsupported sponsor-effect attribution.** Replace both interpretations attributing most of the difference to trial mix with the exact wording in section 6.1. Retain the adjusted intervals and explicitly describe the analysis as exploratory.

2. **`CTGOV_VS_PAPER_REPORT.md`, `referee/RESPONSE_R1.md` — Incorrect universal significance-agreement claim.** Replace the short-answer conclusion with the wording in section 6.2. Report the 20 confirmations, two disputes and six reading-error flags. Address P093 and P102 individually and include the referee-grade sensitivity from section 3. Preserve the frozen results unless a documented amendment authorizes correction.

3. **`CTGOV_VS_PAPER_REPORT.md`, `results/summary.json`, `code/make_figure.py` — Unsupported prevalence-floor framing.** Use the replacement in section 6.3. Change the panel B heading to “Detected registry–paper discrepancies” and the figure footnote to “Rates describe classifications in the audited sample. Classification and linkage errors remain possible.”

4. **`CTGOV_VS_PAPER_REPORT.md` — Overstatement of blinding integrity.** Replace the reassurance paragraph with the wording in section 4.2. Change “Identity was blinded” to “Direct identifiers were targeted for redaction, but complete identity masking was not established.” Report the independent residual-screen counts and the zero initial and final hits from the builder's narrower scan.

5. **`CTGOV_VS_PAPER_REPORT.md` — Unsupported assertion of equivalent linkage effects.** Insert the wording in section 6.4. State that 47/120 packets were unassessable, that seven records exceeded the primary-outcome display cap and that six had additional participant-flow periods beyond those displayed.

6. **`CTGOV_VS_PAPER_REPORT.md`, `results/side_metric.json`, `code/side_metric.py` — Undisclosed date treatment.** Add the following statement and store the corresponding sensitivity counts. “There were 39 Industry and 38 Academic/NIH first submissions dated before primary completion. The main analysis counted these as submitted within 365 days and assigned them day zero for survival analysis. Restricting R1 successes to days 0–365 gave 33.76% and 20.81%, respectively.” Document the four inverted submission/posting dates. Resolve the day-422 median boundary or explicitly document the software convention.

7. **`CTGOV_VS_PAPER_REPORT.md` — Submission and posting are conflated.** Replace references to one-year posting in the side-metric findings with “recorded first results submission within 365 days.” Use the exact generic-subset wording in section 6.5.

8. **`CTGOV_VS_PAPER_REPORT.md` — Incorrect FDA-subset interpretation and unsupported legal claims.** Replace the disappearance and attribution claims with section 6.6, the legal-applicability paragraph with section 6.7 and the disposition interpretation with section 6.8. Change the panel reference to “Panel C shows the full-cohort curves.”

9. **`CTGOV_VS_PAPER_REPORT.md`, `code/make_figure.py` — Overstated keyword classifications.** Use the flag definitions in section 6.9 and the endpoint-specific interpretation in section 6.10. Label the groups “Peptide-keyword flag” and “Generic-keyword proxy” throughout. Identify the six-record false-positive assessment as an unaudited manual judgment unless a private validation record is supplied.

10. **`CTGOV_VS_PAPER_REPORT.md`, `AMENDMENTS.md` — Freeze and implementation reporting.** Replace “pre-registered protocol” with “locally frozen protocol” absent an independent registration record. Replace “partial runs discarded unread” with “partial runs discarded after one format check and inspection of transcript headers and token counts.” Document selected-field retrieval followed by full audit-record retrieval.

11. **`results/summary.json` and its generating code — Missing uncertainty and inaccurate power note.** Add the raw-agreement bootstrap intervals of 0.775–0.900 and 0.841667–0.950. Replace the power note with “At 60 pairs per group, exact two-sided Fisher-test power for a 20-point difference is approximately 60% at rates of 20% versus 40%, and 54% at rates of 30% versus 50%.” Record this as a correction without rewriting the frozen protocol.

12. **`code/privacy_scan.py`, `results/privacy_scan.json`, `referee/` — Incomplete final privacy certification.** Add an independent positive control for the case-sensitive journal dictionary, scan referee text files recursively, expand sponsor coverage to both downloaded cohorts, and correctly decode compressed international PNG text. Repeat the scan after all referee files and revised public outputs exist. Require zero hits and detection of every positive-control class.

## Optional suggestions

1. Add a post hoc sponsor-cluster bootstrap sensitivity to quantify the effect of repeated lead sponsors.

2. Report the one-classification Fisher sensitivity from section 7.2 alongside the adjudication sensitivities.

3. Present assessability by phase and sponsor stratum, together with publication-before-completion frequencies.

4. Add a blinded validation sample from categories 1, 2 and 5 to investigate false negatives and article-linkage errors.

5. Present first posting as a separate exploratory endpoint, with its own date definition and uncertainty.

6. Add a flow diagram distinguishing registry eligibility, article linkage, unique matches, capped matches, audited pairs and assessable pairs.

7. Archive a final analysis-code manifest covering the post-amendment scripts, referee materials and public outputs, while retaining the original freeze manifest unchanged.

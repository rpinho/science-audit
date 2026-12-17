# Ghost Trials and Moving the Goalposts

**Vanished patient data and post-start primary-outcome switching across ClinicalTrials.gov Phase 2 and 3 trials**

Frozen-protocol study. Registry snapshot 2026-12-17T10:00:07 (ClinicalTrials.gov API v2); analysis cutoff 2026-12-17. Local research only. No trial, sponsor, investigator, journal or drug is named anywhere in this report.

## Summary in plain English

- **27,961** Phase 2 or 3 trials on ClinicalTrials.gov were marked completed with primary completion between 2015 and 2023. Their registered enrollment totaled **9,957,754** people.
- **6,716 of them (24.0%)** had, by December 2026, no results posted on the registry and no publication that cites the trial's registry number, either linked on the registry or found in PubMed. Those trials enrolled **1,039,630** people (10.4% of all enrolled).
- Some of these trials were in fact published, in papers whose PubMed record does not carry the registry number (about half cite it in their full text). A search of a random 100 of them (by title, drug, disease, investigator and protocol number, in PubMed and Europe PMC, with two AI checkers) found a results publication for **20 of 100** (20%, 95% CI 13-29%). Taking that into account, about **5,373 trials** (95% CI 4,776-5,820) and about **845,311 enrolled people** (95% CI 708,604-959,285) had no public results in the sources searched. The estimate depends on how many publications the validation searches recovered.
- With longer candidate lists (amendment A8, sensitivity), 32 of 100 were found published, giving about 4,567 trials and 790,351 enrolled people.
- Trials led by universities, hospitals and government bodies were more often missing results (28.2%) than industry-led trials (19.1%). Industry trials posted registry results more often (68% vs 41%), while the share with any NCT-linked publication was similar (59% vs 53%).
- In a random cohort of 1,200 completed Phase 2/3 trials with posted results (primary completion 2018-2025), 999 were registered by their start date and had a complete archived version history. The registered primary-outcome text at the end differed from the text registered before the start in **94%** of them (93-95%); in 84% at least one edit came after primary outcome data collection ended.
- Two blind AI raters graded a stratified sample of 180 changed trials. Among prospectively registered trials with complete archived histories in the study population, an estimated **18.6%** (95% CI 13.5-24.1%) had a substantive goalpost move: a primary outcome added, dropped, demoted or replaced after the trial started.
- The industry estimate minus the academic estimate was -22.0 percentage points (95% CI -32.8 to -10.9).
- Only 8 of 96 trials in the significance comparison reported a usable primary p-value. Of those, 1/5 with a substantive change and 0/3 with no detected edit reported a significant result (Fisher exact p = 1). The available p-values leave this comparison inconclusive.
- None of this is evidence of misconduct. Registries allow edits, many edits are legitimate, and an unpublished trial may have reasons this study cannot see. The numbers describe public records.

![Figure](figures/ghost_trials_and_goalposts.png)

## What was done

The protocol, the configuration and every AI prompt were frozen and hashed (`PROTOCOL_FROZEN.md`, `FREEZE_MANIFEST.json`) before any full study record, PubMed record or version history of an eligible trial was downloaded. Every later change is a dated amendment in `AMENDMENTS.md` (18 so far, A1-A18).

**Part A, the census.** All completed interventional trials with Phase 2 or Phase 3 (including Phase 1/2 and 2/3) and primary completion 2015-01-01 to 2023-12-31 were pulled from the ClinicalTrials.gov API v2. For each trial: results posted on the registry; publications linked on the registry (types RESULT or DERIVED); and any PubMed record whose XML mentions the trial's registry number (batched PubMed searches, then each record parsed for the number). A positive control searched 150 trials one at a time: the batched method recovered 173 of 173 publications, with 0 trial-level disagreements. A trial with no registry results and no linked or PubMed-indexed publication of any kind (protocol papers included) is an **apparent ghost trial**. Even protocol papers count as publications under this definition.

**Validation.** 100 apparent ghost trials were drawn at random (seed 20261217). For each, five automated searches (Europe PMC full text for the registry number; protocol number in PubMed and Europe PMC; drug + disease in PubMed; investigator + drug or disease in PubMed; title words in Europe PMC) produced up to 15 candidate papers. Two AI checkers, each in a fresh process with no tools and no memory, decided independently whether any candidate reports results of that exact trial; disagreements went to two blind adjudicators, and remaining ties counted as "published" (the choice that shrinks the headline).

**Part B, the history audit.** The official ClinicalTrials.gov version-history endpoint refuses scripted clients (HTTP 403 behind an access check), and the documented API has no history. We did not work around that block. Instead we used the Internet Archive's public, documented Wayback Machine APIs, which hold copies of that same official endpoint's responses captured in early February 2025, and the current API v2 record as the final version. From 1,200 randomly drawn trials (600 industry, 600 academic/government; completed, Phase 2/3, results posted, primary completion 2018-2025) we found, for each trial with a complete archived history, the last version dated on or before the start date (the **baseline**) and compared its primary outcomes (title, time frame, description, after normalizing case, spacing, punctuation and HTML/markdown encoding) with the current record. To find edits, we compared the ends of each interval and checked the midpoint when the ends differed. We compared each edit date with the primary completion date. The estimates treat trials registered after their start date separately.

**Blind grading.** We sampled changed trials by sponsor and edit timing. We started with up to 45 in each group, then filled the remaining places from larger groups to reach 180 (amendment A10). The packets showed the successive primary-outcome texts, secondary-outcome titles before the trial and at the end, and broad design context. We screened for dates, sponsors, investigators, registry numbers, product names and p-values. Claude Opus and Codex CLI independently assigned one of four grades for the net change and for each edit: wording only, a change in time frame or measurement, a substantive change to which outcome was primary, or unassessable. Two blind adjudicators reviewed each disagreement. Remaining ties took the least-claim grade. We divided the weighted count in each category by the weighted count of eligible trials. We repeated both sampling steps 10,000 times to calculate confidence intervals.

A broader check found organization, citation and treatment references in some initial packets. We removed those references and reran the affected ratings in fresh processes. We retained earlier responses only when the full prompt matched byte for byte. An independent audit found references and observed results that the automated check missed. We rebuilt and graded all 180 packets again. The revised automated scan found zero hits (amendments A13 and A15).

## Part A results: the ghost-trials census

Of 27,961 trials, 14,918 posted registry results, 14,221 had a registry-linked result or derived publication, 14,686 had a PubMed record citing the registry number, and 21,245 had at least one of results or a publication.

### Apparent ghost trials (no registry results, no linked or NCT-indexed publication)

| Group | Trials | No results, no publication | Share (95% CI) | Enrolled patients | Patients in those trials | Share |
|---|---:|---:|---:|---:|---:|---:|
| All trials | 27,961 | 6,716 | 24.0% (23.5-24.5%) | 9,957,754 | 1,039,630 | 10.4% |
| Industry sponsor | 12,742 | 2,431 | 19.1% (18.4-19.8%) | 5,186,102 | 541,222 | 10.4% |
| University, hospital, government or network sponsor | 15,177 | 4,274 | 28.2% (27.5-28.9%) | 4,769,301 | 498,019 | 10.4% |
| Individual or unclassified sponsor | 42 | 11 | 26.2% (15.3-41.1%) | 2,351 | 389 | 16.5% |

By disease area (mutually exclusive, in the order shown; from the registry's MeSH terms and condition text):

| Group | Trials | No results, no publication | Share (95% CI) | Enrolled patients | Patients in those trials | Share |
|---|---:|---:|---:|---:|---:|---:|
| Cancer/Oncology | 8,045 | 1,667 | 20.7% (19.8-21.6%) | 1,307,671 | 149,792 | 11.5% |
| Alzheimer's/Dementia | 312 | 57 | 18.3% (14.4-22.9%) | 57,032 | 7,186 | 12.6% |
| Cardiovascular | 1,914 | 419 | 21.9% (20.1-23.8%) | 927,532 | 40,893 | 4.4% |
| Mental Health | 1,570 | 310 | 19.7% (17.9-21.8%) | 271,674 | 37,481 | 13.8% |
| Other | 16,120 | 4,263 | 26.4% (25.8-27.1%) | 7,393,845 | 804,278 | 10.9% |

Exploratory (not in the frozen protocol): of the 6,716 apparent ghost trials, 251 had submitted results to the registry that were returned in quality-control review and never posted (28,347 enrolled patients), and 279 had filed a certification to delay results. Neither makes results public, so both stay in the count.

Disease area by sponsor (share of trials that are apparent ghosts):

| Disease area | Industry | University/hospital/government |
|---|---:|---:|
| Cancer/Oncology | 15.0% of 2,551 | 23.3% of 5,486 |
| Alzheimer's/Dementia | 13.6% of 176 | 24.3% of 136 |
| Cardiovascular | 18.9% of 750 | 23.9% of 1,157 |
| Mental Health | 16.9% of 557 | 21.4% of 1,007 |
| Other | 20.5% of 8,708 | 33.4% of 7,391 |

FDA-regulated drug flag and generic-drug trials:

| Group | Trials | No results, no publication | Share (95% CI) | Enrolled patients | Patients in those trials | Share |
|---|---:|---:|---:|---:|---:|---:|
| FDA-regulated drug: yes | 8,760 | 580 | 6.6% (6.1-7.2%) | 2,707,014 | 84,862 | 3.1% |
| FDA-regulated drug: no | 7,241 | 3,194 | 44.1% (43.0-45.3%) | 3,345,375 | 587,640 | 17.6% |
| FDA-regulated drug: not stated | 11,960 | 2,942 | 24.6% (23.8-25.4%) | 3,905,365 | 367,128 | 9.4% |
| Generic-drug trials | 7,153 | 1,565 | 21.9% (20.9-22.9%) | 2,001,491 | 189,636 | 9.5% |
| Other drug trials | 15,307 | 3,389 | 22.1% (21.5-22.8%) | 4,275,856 | 466,600 | 10.9% |
| No non-control drug intervention | 5,501 | 1,762 | 32.0% (30.8-33.3%) | 3,680,407 | 383,394 | 10.4% |
| Generic-drug trials, industry sponsor | 1,810 | 259 | 14.3% (12.8-16.0%) | 776,646 | 51,285 | 6.6% |
| Generic-drug trials, university/hospital/government sponsor | 5,327 | 1,302 | 24.4% (23.3-25.6%) | 1,223,992 | 138,193 | 11.3% |

"Generic-drug trials" test only drugs that have an approved generic (ANDA) in the FDA Orange Book: a proxy for repurposing off-patent drugs. The registry flag for FDA-regulated drugs is missing on many older or non-US records.

By year of primary completion:

| Year | Trials | Apparent ghosts | Share |
|---|---:|---:|---:|
| 2015 | 3,489 | 943 | 27.0% |
| 2016 | 3,446 | 899 | 26.1% |
| 2017 | 3,055 | 731 | 23.9% |
| 2018 | 3,087 | 671 | 21.7% |
| 2019 | 3,068 | 631 | 20.6% |
| 2020 | 2,874 | 599 | 20.8% |
| 2021 | 2,954 | 674 | 22.8% |
| 2022 | 3,024 | 767 | 25.4% |
| 2023 | 2,964 | 801 | 27.0% |

**Stricter definition (G2).** Counting only publications dated on or after the primary completion month and not typed as a protocol: 7,450 apparent ghost trials (26.6%), 1,205,006 enrolled patients.

**Sensitivity analyses (apparent ghosts, G1):**

| Group | Trials | No results, no publication | Share (95% CI) | Enrolled patients | Patients in those trials | Share |
|---|---:|---:|---:|---:|---:|---:|
| Excluding Phase 1/2 trials | 24,503 | 5,756 | 23.5% (23.0-24.0%) | 9,698,960 | 980,039 | 10.1% |
| Primary completion 2015-2022 | 24,997 | 5,915 | 23.7% (23.1-24.2%) | 8,708,222 | 911,699 | 10.5% |
| Primary completion on or before 2022-12-17 (full 4 years) | 24,805 | 5,849 | 23.6% (23.1-24.1%) | 8,612,783 | 890,609 | 10.3% |
| Primary completion on or before 2023-12-17 (full 3 years) | 27,791 | 6,658 | 24.0% (23.5-24.5%) | 9,923,428 | 1,031,509 | 10.4% |
| Excluding trials enrolling more than 10,000 | 27,870 | 6,710 | 24.1% (23.6-24.6%) | 6,597,903 | 932,223 | 14.1% |
| PubMed link only if the registry number is in the databank field, title or abstract | 27,961 | 6,892 | 24.6% (24.1-25.2%) | 9,957,754 | 1,092,850 | 11.0% |

Linkage notes: 176 trials count as published only because a PubMed record mentions their registry number outside the databank field, title and abstract (for example in a reference list); 1 apparent ghost has a PubMed mention with a non-standard spelling of the number; 23 PubMed ids returned by a search or linked on the registry returned no record.

### Validation of unlinked publications (100 random apparent ghosts)

- Published, but not linked by registry number on the registry or in PubMed: **20/100** (20%; Wilson 95% CI 13.3-28.9%; Clopper-Pearson 12.7-29.2%).
- Patient-weighted share published: 18.7% (bootstrap 95% CI 7.7-31.8%).
- The two checkers agreed on 99 of 100 trials.
- 10 of the 20 matched papers were found by searching full text for the registry number: they cite it in the paper, but their PubMed record does not carry it.
- If the 1 ties had been counted as unpublished: 19/100, adjusted 5,440 trials and 863,083 registered enrollments.
- **Search limits.** The original searches retrieved up to 20 hits per query, ranked candidates by the number of queries returning them and by publication year, and showed at most 15 candidates. If an abstract was available, the packet included up to 2,500 characters. The original ranking could omit direct matches.
- The original packets included abstracts for 1,173 of 1,326 candidate entries. 154 specific or broad searches returned the original maximum of 20 hits.
- **Sensitivity with expanded lists (amendment A8):** the 80 trials judged unpublished were re-checked with up to 40 candidates each after paging through capped specific searches, using full dates where available and showing up to 1,500 abstract characters. 12 more were found published, so 32/100 (32%; Wilson 95% CI 24-42%); adjusted 4,567 trials (95% CI 3,918-5,126) and 790,351 enrolled patients (95% CI 649,119-906,704).
- **Validation-adjusted estimate:** 5,373 trials (95% CI 4,776-5,820) and 845,311 enrolled patients (95% CI 708,604-959,285), down from 6,716 trials and 1,039,630 patients. Breakdowns apply the overall factor, which assumes a similar unlinked-publication rate across groups.

## Part B results: moving the goalposts

**Archived history available** (complete versions 0..N in the archive):

| Sponsor | Cohort | History complete | No captures | Gaps / no version 0 | Fetch failed |
|---|---:|---:|---:|---:|---:|
| Industry | 600 | 593 | 6 | 0 | 1 |
| Academic/NIH | 600 | 597 | 1 | 0 | 2 |

Registered after the trial started (retrospective; baseline = first version; sensitivity only):

- Industry: 91 of 593 (15%); primary-outcome text changed since first registration in 88 of 91 (97%).
- Academic/NIH: 100 of 597 (17%); primary-outcome text changed since first registration in 91 of 100 (91%).

**Deterministic flags, prospectively registered trials** (baseline = last version on or before the start date):

| | Industry | University/hospital/government | All |
|---|---:|---:|---:|
| Trials | 502 | 497 | 999 |
| Any primary-outcome text changed (net) | 485 (97%; 95-98%) | 456 (92%; 89-94%) | 941 (94%; 93-95%) |
| Title or time frame changed | 453 (90%; 87-93%) | 407 (82%; 78-85%) | 860 (86%; 84-88%) |
| Title changed | 410 (82%; 78-85%) | 353 (71%; 67-75%) | 763 (76%; 74-79%) |
| Time frame changed | 387 (77%; 73-81%) | 313 (63%; 59-67%) | 700 (70%; 67-73%) |
| Description only | 32 (6%; 5-9%) | 49 (10%; 8-13%) | 81 (8%; 7-10%) |
| Number of primary outcomes changed | 125 (25%; 21-29%) | 106 (21%; 18-25%) | 231 (23%; 21-26%) |
| At least one edit after primary completion | 446 (89%; 86-91%) | 392 (79%; 75-82%) | 838 (84%; 81-86%) |
| Changed: only during the trial / any after primary completion / timing unclear | 2 / 446 / 37 | 13 / 392 / 51 | 15 / 838 / 88 |
| Changed and then changed back (not rated) | 0 | 0 | 0 |

The industry rate of any net change minus the academic rate was 4.9 percentage points (Newcombe 95% CI 2.0 to 7.9, Fisher exact p = 0.0011). Weighting both sponsor groups to the study population, 94.6% had a net change.

**Parsing check.** For 593 trials, the last archived and current records had the same submission date. The primary-outcome text differed in 0 after normalization.
**Full-version check.** We read all 882 archived versions across 40 randomly selected trials. In the 32 trials where we used bisection, it missed 0 of 38 archived edits (0.0%) and flagged 0 spurious edits. The baseline differed for 0 trials. The net comparison with the current record differed for 0 trials.

### Blind grading of the changes

Each row shows the graded sample. The late or unclear group includes at least one confirmed post-completion edit or an edit with unclear timing.

| Group | Eligible changed trials | Graded | Wording only | Time frame or measure | Substantive goalpost move | Unassessable |
|---|---:|---:|---:|---:|---:|---:|
| Industry, changes during trial | 2 | 2 | 1/2 (50%; 9-91%) | 1/2 (50%; 9-91%) | 0/2 (0%; 0-66%) | 0/2 (0%; 0-66%) |
| Industry, late or unclear timing | 483 | 82 | 38/82 (46%; 36-57%) | 34/82 (41%; 31-52%) | 8/82 (10%; 5-18%) | 2/82 (2%; 1-8%) |
| University, hospital or government, changes during trial | 13 | 13 | 8/13 (62%; 36-82%) | 4/13 (31%; 13-58%) | 1/13 (8%; 1-33%) | 0/13 (0%; 0-23%) |
| University, hospital or government, late or unclear timing | 443 | 83 | 26/83 (31%; 22-42%) | 28/83 (34%; 24-44%) | 29/83 (35%; 26-46%) | 0/83 (0%; 0-4%) |

The two raters agreed on 151 of 180 net grades (83.9%, Cohen's kappa 0.75, bootstrap 95% CI 0.67 to 0.83). The adjudicators agreed on 16 disputed grades. The tie rule resolved 13 remaining cases.

**Population estimates** (prospectively registered Phase 2/3 trials with posted results, primary completion 2018-2025, complete archived history; two-phase Horvitz-Thompson, bootstrap 95% CI):

| Category | All | Industry | University/hospital/government | Industry minus academic |
|---|---:|---:|---:|---:|
| Wording only | 38.4% (31.2-45.6%) | 44.8% (34.3-55.2%) | 29.5% (20.7-38.7%) | 15.3 pp (1.5 to 29.0) |
| Time frame or measure changed | 36.2% (29.2-43.4%) | 40.1% (29.8-50.6%) | 30.9% (22.0-40.1%) | 9.2 pp (-5.0 to 22.9) |
| Substantive goalpost move | 18.6% (13.5-24.1%) | 9.4% (3.5-16.1%) | 31.3% (22.4-40.8%) | -22.0 pp (-32.8 to -10.9) |
| Unassessable | 1.4% (0.0-3.4%) | 2.3% (0.0-5.9%) | 0.0% (0.0-0.0%) | 2.3 pp (0.0 to 5.9) |
| Substantive move after primary completion (strict) | 12.9% (8.5-17.6%) | 5.9% (1.2-11.6%) | 22.6% (14.2-31.3%) | -16.7 pp (-26.5 to -6.8) |
| Substantive move after primary completion (lenient) | 13.3% (8.9-18.1%) | 5.9% (1.2-11.6%) | 23.6% (15.1-32.4%) | -17.8 pp (-27.7 to -7.8) |
| Substantive move, any confirmed edit after primary completion | 17.6% (12.6-23.0%) | 9.4% (3.5-16.1%) | 29.0% (20.3-38.2%) | -19.6 pp (-30.4 to -8.7) |
| Substantive move tied to a confirmed post-completion edit | 12.9% (8.5-17.6%) | 5.9% (1.2-11.6%) | 22.6% (14.2-31.3%) | -16.7 pp (-26.5 to -6.8) |

Tags on trials with substantive changes (more than one tag per trial): wording 19, metric 19, added 16, timeframe 15, replaced 15, demoted 11, dropped 11, promoted 10.

### Do trials that moved the goalposts report more significant primary results?

We counted a trial as significant if any primary analysis reported an exact p-value below 0.05 or an upper bound of 0.05 or lower. We excluded trials without a usable primary p-value from the tests.

| Group | Trials | Any significant primary result | No significant primary result | No parseable primary p-value | Share significant (among trials with a p-value) |
|---|---:|---:|---:|---:|---:|
| Substantive goalpost move (graded) | 38 | 1 | 4 | 33 | 20% (4-62%) |
| No primary-outcome edit detected | 58 | 0 | 3 | 55 | 0% (0-56%) |

The rate in the graded group minus the rate in the group with no detected edits was 20.0 percentage points (Newcombe 95% CI -38.5 to 62.4, Fisher exact p = 1).
The sponsor-stratified Mantel-Haenszel test gave p = 0.724 with continuity correction and p = 0.157 without it. 1 of 2 sponsor groups with p-values in both comparison groups had both significant and nonsignificant results.
There were no significant results in the group with no detected edits. The pooled odds ratio has no finite estimate or confidence interval.

## Limitations

- **Search coverage.** Results may exist in places this study did not search (other registries, regulators, journals not indexed in PubMed or Europe PMC, non-English outlets, company sites). The 100-trial validation measures how much of this the searches miss, but only for what PubMed and Europe PMC hold.
- **Registered enrollment.** The census listed 27,651 actual counts, 298 estimates and 12 counts with unspecified type. Among apparent ghosts, 140 trials had estimated enrollment, totaling 18,988. Registered counts can differ from the number analysed.
- **History source.** Most archived versions were captured in February 2025. For later edits, the archive and current record give only a date range. Capture may depend on trial features, which could affect estimates for trials with complete archived histories. In one prospective trial, the archive ended before the trial started, so intervening pre-start edits may be missing.
- **Text comparison** flags harmless edits. Bisection can miss changes that are later reversed. AI raters can misclassify changes.
- **The significance comparison is observational.** Trials that change outcomes differ in design, size and field.
- Disease areas, sponsor classes and generic-drug status come from registry fields and simple rules; errors in the registry carry through.

## Integrity checks

- Frozen protocol, config and prompts hashed before any eligible record was downloaded; amendments dated (`AMENDMENTS.md`).
- PubMed linkage positive control: 173/173 recovered.
- Parsing negative control: 0 false changes in 593 trials.
- The automated blinding scan found zero hits in the grading packets before rating (`private/goalpost/blinding_scan.json`).
- Privacy scan of public files: 0 identifier hits across the files listed in the receipt; positive controls detected: True (`results/privacy_scan.json`).
- The independent Codex CLI audits are in `referee/REFEREE_R1_CODEX.md` and `referee/REFEREE_R2_CODEX.md`. The response to Round 1 is in `referee/RESPONSE_R1.md`.

## Reproduce

`run_all.sh` runs the pipeline from ClinicalTrials.gov, PubMed, Europe PMC and the Internet Archive. Restore the saved FDA Orange Book ingredient file before running it. The exploratory registry annotations use the saved annotation snapshot in `data/ctgov/g1_annotations.jsonl`. The locally verified PubMed reconciliation and the packet exception map are also stored in the private inputs. `code/run_codex_stage.sh` runs Codex verification, grading, adjudication and review.

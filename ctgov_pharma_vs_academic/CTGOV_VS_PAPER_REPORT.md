# ClinicalTrials.gov results vs. published papers: Industry vs. Academic/NIH

Status: local study with a locally frozen protocol (hashes in `FREEZE_MANIFEST.json`, no external registration).
Independent referee pass done and answered (`referee/`). Data cut-off 2026-12-17. Not published.

No trial, paper, sponsor, journal, author or drug is named anywhere in this report. A difference between a registry
record and a paper is a difference between two documents (data cut-off, analysis population, correction or a
data-entry slip). It is never treated here as evidence of misconduct.

## What was asked

1. **Registry vs. paper.** Take completed phase 2/3 trials (primary completion 2019-2026) that posted structured
   results on ClinicalTrials.gov and have a results article in the PMC Open Access subset. How often do the
   registry's primary-outcome results and the article disagree? Compare Industry lead sponsors with
   Academic/NIH/cooperative-group lead sponsors.
2. **Side question, registry only.** How often, and how fast, do completed phase 2/3 trials (2019-2024) submit
   results, by sponsor type? Also for two keyword-defined subsets: peptide-drug trials, and trials testing only
   long-generic (off-patent) drugs.

## Short answer

1. **Registry vs. paper (120 audited pairs, 60 per sponsor type).** A material primary-outcome discrepancy was found
   in 6 of 60 Industry pairs (10.0%) and 16 of 60 Academic/NIH pairs (26.7%).
   - Difference -16.7 percentage points (95% CI -30.1 to -2.7, Newcombe; bootstrap -30.0 to -3.3).
   - Fisher exact p = 0.032; permutation p = 0.032. This was the single pre-specified test.
   - Moving one classification toward the null would take p above 0.05 (0.053 or 0.062).
   - The direction held in every pre-specified sensitivity analysis, for each rater alone, under the blind referee's
     grades (5/60 vs. 16/60, p = 0.015) and with resampling by sponsor (bootstrap 95% CI -30.7 to -2.9 points).
2. **No pair received a final conclusion-changing grade** (0/60 in each group, upper 95% bound about 6%). Direction or
   significance could not be compared in many pairs. One Academic/NIH pair had a registry 95% CI that includes zero
   while the paper's excludes it, with matching point estimates and p-values (most likely a sign slip in the registry
   entry). The two adjudicators split on it, so the frozen least-claim rule kept it as a material discrepancy. The
   blind referee graded it conclusion-changing.
3. **These data cannot separate sponsor type from other differences.**
   - Sponsor-type masking failed. Identifiers were redacted, but when the raters named a sponsor type they were right
     every time (Claude 118 of 118, Codex 85 of 85).
   - The two samples are different kinds of trials. Academic/NIH pairs were mostly phase 2 (49 of 60 without a phase 3
     component), smaller (median 94 vs. 218 participants) and less often randomized (50% vs. 78%).
   - In a post hoc check, among trials without a phase 3 component the rates were 6/25 (24%) Industry vs. 14/49 (29%)
     Academic/NIH. Exploratory adjustment for phase 3, randomization and enrollment gave an Industry odds ratio of 0.50
     (95% CI 0.16 to 1.51; unadjusted 0.31). Uncertainty is considerable.

   The observed mismatch rate was lower in the sampled Industry pairs. These data cannot separate sponsor-type
   differences from trial composition, selection or differential classification.
4. **Registry results submission (census of 17,269 trials).**
   - Overall, Industry trials more often had a recorded first results submission within 365 days of primary
     completion: 34.2% vs. 21.2% (difference 13.0 points, 95% CI 11.7 to 14.4). By the cut-off: 65.4% vs. 41.7%.
   - Within the registry's FDA-regulated-drug subset the one-year difference reversed: 44.1% vs. 46.9%, -2.8 points
     (95% CI -5.0 to -0.5). By the cut-off, -1.2 points (95% CI -2.8 to +0.3).
   - That flag is set for 62.3% of Industry trials and 32.5% of Academic/NIH trials. The overall comparison reflects
     both the different share of trials carrying the flag and different submission rates in the remaining records
     (17.9% vs. 8.8% outside the subset).
5. **Keyword subsets.**
   - The generic-keyword proxy (trials testing only long-generic drugs) is mostly academic-led: 1,712 of 1,970 trials
     (87%). One-year submission: 18.2% Industry vs. 20.5% Academic/NIH (difference -2.3 points, 95% CI -7.0 to +3.2).
     By the cut-off: 50.8% vs. 39.4% (+11.3 points, 95% CI +4.8 to +17.8).
   - The peptide-keyword flag splits about evenly between sponsor types (313 vs. 318). One-year submission: 41.9% vs.
     29.6%.

## Methods

The plan is `PROTOCOL_FROZEN.md`. Its SHA-256 and those of the rater prompts and keyword lists were written to
`FREEZE_MANIFEST.json` before any results record or article text was downloaded. Later run records in the same file
hash the code, the blinded packets, the rater outputs and the final categories, each before the next step. The
manifest shows internal consistency only; it is not an independent timestamp. Amendments (`AMENDMENTS.md`):
- A1: redaction hardening, before any rating.
- A2: rater effort pinned to "high" a few minutes into rating. The partial runs were discarded after one format check
  of one output and a look at the transcript headers and token counts.
- A3: post hoc analyses, labelled as such.
- A4: implementation and reporting notes made after the referee.

**Cohort.** ClinicalTrials.gov API v2 (version 2.0.5, data timestamp 2026-12-17):
- completed and interventional;
- a phase list containing PHASE2 or PHASE3;
- primary completion 2019-01-01 to 2026-12-17;
- results posted with at least one primary outcome.

Industry = lead sponsor class INDUSTRY (5,716 trials). Academic/NIH = lead sponsor class NIH, OTHER, NETWORK or FED
(4,236 trials). The cohort was downloaded with selected fields. Full records were then fetched for the audited
trials (A4). Trials were processed in a fixed order given by SHA-256 of seed 20261217 and the trial ID.

**Linking each trial to its article, with no human choice.**
1. Candidates: registry RESULT and DERIVED references, plus a PubMed search on the trial number (secondary-ID or
   title/abstract field).
2. Eligible if all hold:
   - in the PMC Open Access subset with full-text XML;
   - not a review, protocol, comment, erratum or similar publication type;
   - the title does not mark it as a secondary, post hoc, subgroup, extension, design or economic paper;
   - it names at most 2 trial numbers;
   - not retracted.
3. Ranking: registry RESULT reference first, then a trial publication type, then the earliest date, then the lowest
   PubMed ID. One article per trial and one trial per article.

Flow:

| Step | Industry | Academic/NIH |
|---|---|---|
| Trials with posted primary results | 5,716 | 4,236 |
| No eligible article | 3,592 | 2,977 |
| Article already used by another trial | 91 | 8 |
| Matched | 2,033 (35.6%) | 1,251 (29.5%) |
| Capped, in seeded order | 400 | 400 |
| Audited (first 60 in seeded order) | 60 | 60 |
| Assessable | 35 | 38 |

**Packets.** Each pair became one packet with two parts.
- Registry part: primary outcome results, up to 6 outcomes shown (definitions, analyzed N per arm, values, CIs,
  p-values, analyses), the first two participant-flow periods, serious adverse events and deaths per arm.
- Article part: abstract, methods, results, tables and figure captions. Introduction, discussion, funding,
  competing-interest, acknowledgement, ethics and data-sharing text was dropped.

Redaction used consistent placeholders on both sides:
- intervention names and codes;
- trial acronyms and IDs;
- sponsor, collaborator and journal names;
- author and investigator names;
- registration numbers, DOIs and URLs;
- organisation names, including a fixed company list;
- sentences about funding, donations, competing interests or data sharing.

The builder's scan for each pair's own identifiers found zero in its packet. The referee independently screened all
120 packets: zero registration, DOI, PubMed and URL patterns, zero own-sponsor, own-journal and own-author hits. A few
broad-pattern collisions were generic words or a different sponsor's name used as a scale or criteria label. Direct
identifiers were targeted for redaction, but complete identity masking was not established.

**Raters.**
- Rater A: Claude (opus, effort high, no tools).
- Rater B: Codex CLI (gpt-6.3-astra, reasoning effort high, read-only sandbox).

Each packet ran in a fresh process with no personal context, in an empty folder. No Codex run executed a command.
Both raters used the same frozen rubric with five categories:
- clean match;
- harmless reporting slip;
- primary-outcome discrepancy with the conclusion holding. This means at least one of: a 10% relative or 2
  percentage-point difference, an arm N off by 10% or more, or the primary outcome switched or omitted;
- conclusion-changing discrepancy;
- unassessable.

**Adjudication.** Every disagreement went to two fresh adjudicators (Claude and Codex). They saw the two ratings
unlabelled, in seeded order. If the adjudicators disagreed, the less severe category was kept, in the order
unassessable < clean < harmless < discrepancy < conclusion-changing. Final categories were hashed before the sponsor key
was joined.

**Statistics.**
- Each proportion: Wilson, Clopper-Pearson and bootstrap 95% CIs (B = 10,000).
- Differences: Newcombe and stratified-bootstrap CIs, Fisher exact and permutation p (10,000).
- Agreement: raw % and Cohen's kappa with bootstrap CIs.
- Side metric: Kaplan-Meier time to first results submission, log-rank test.
- Power, corrected after the referee. The frozen note said about 80% power for a 20-point difference. Exact Fisher
  power at 60 per group is 60% for 20% vs. 40%, and 54% for 30% vs. 50%.

## Results: registry vs. paper

Final categories (count of 60 per group):

| Category | Industry | Academic/NIH |
|---|---|---|
| Clean match | 25 | 14 |
| Harmless reporting slip | 4 | 8 |
| Primary-outcome discrepancy, conclusion holds | 6 | 16 |
| Conclusion-changing discrepancy | 0 | 0 |
| Unassessable | 25 | 22 |

Whole distribution, permutation chi-square p = 0.025.

| Estimate | Industry | Academic/NIH | Difference (95% CI) | Fisher p |
|---|---|---|---|---|
| P1 (primary): discrepancy or conclusion-changing, all pairs | 6/60 = 10.0% (Wilson 4.7-20.1; exact 3.8-20.5) | 16/60 = 26.7% (17.1-39.0; 16.1-39.7) | -16.7 pts (-30.1 to -2.7) | 0.032 |
| S1: conclusion-changing only | 0/60 (0-6.0) | 0/60 (0-6.0) | 0 | 1.00 |
| S2: P1 among assessable pairs | 6/35 = 17.1% | 16/38 = 42.1% | -25.0 pts (-43.1 to -3.9) | 0.024 |
| S5: P1, ties to the more severe category | 8/60 | 20/60 | -20.0 pts (-34.1 to -4.8) | 0.017 |
| S6: P1, Rater A alone | 4/60 | 17/60 | -21.7 pts (-34.7 to -8.2) | 0.003 |
| S6: P1, Rater B alone | 7/60 | 18/60 | -18.3 pts (-32.2 to -3.8) | 0.023 |
| S8: Academic/NIH without industry collaborator | 6/60 | 13/42 = 31.0% | -21.0 pts (-36.9 to -5.3) | 0.010 |
| Referee grades for the 2 disputed pairs (post hoc) | 5/60 | 16/60 | -18.3 pts (-31.5 to -4.7) | 0.015 |

**What P1 measures.** P1 is the share of all audited pairs classified as having a material or conclusion-changing
discrepancy. Unassessable pairs count in the denominator without contributing events. The packets cannot show
discrepancies hidden in supplements, other papers or registry outcomes beyond the display cap. Linkage and grading
errors can also add false positives. So the rate is an operational measure of detected discrepancies, with no
established bound on true prevalence. Only open-access articles were eligible, which also limits any
population-wide reading.

**What the discrepancies were.** Mostly an analyzed arm N or a primary value beyond the threshold, in both groups.
Primary outcomes switched or omitted were more often in Academic/NIH pairs. The raters' likely explanations were mostly
"analysis population" or "unexplained". "Registry entry" came up 7 times for Academic/NIH pairs and once for Industry
pairs.

**Unassessable pairs (25 and 22).** Almost all were graded unassessable because the linked article was not the main
results report, despite the automated screens. This cut the comparable samples to 35 and 38 pairs. The rate was
similar overall but varied with trial type:
- Industry: 19 of 35 with a phase 3 component vs. 6 of 25 without.
- Academic/NIH: 6 of 11 vs. 16 of 49.

Differential selection of comparable reports is possible, and its effect on the difference is unknown. Twenty audited
articles were dated before the registry primary completion date (5 Industry, 15 Academic/NIH); 15 of these were
unassessable. Seven audited records had more than 6 primary outcomes (3 of them graded as discrepancies), and six had
more than two participant-flow periods; those parts were not shown to the raters.

**Agreement.**
- Raw agreement 84.2% (bootstrap 95% CI 77.5 to 90.0).
- Cohen's kappa 0.78 (0.69 to 0.86) for five categories.
- Binary P1 indicator: 90.0% agreement (84.2 to 95.0), kappa 0.68 (0.49 to 0.83).
- All 19 disagreements were adjudicated. The adjudicators agreed on 9; the least-severe rule settled 10.

**Blind referee re-grade.** A separate Codex referee re-graded all 22 pairs with a final discrepancy grade, blind to
sponsor (it did see the final category and both ratings). It confirmed 20 and disputed 2:
- One Industry pair: the referee would grade it a harmless slip. The 11% arm-N gap compares an outcome-specific count
  with a broader analysis set.
- One Academic/NIH pair: the referee would grade it conclusion-changing (the CI sign conflict above).

It also flagged reading errors in 6 individual ratings, none of which changed the final category. The frozen
categories are unchanged; the referee-grade results are in the table above. The re-grade covered only positive grades,
so it says nothing about missed discrepancies among clean, harmless or unassessable pairs.

**Sponsor-type masking (pre-specified check, failed).** After grading, each rater guessed the sponsor type:
- Claude named a type for 118 packets and was right on all 118.
- Codex said "cannot tell" for 35 and was right on all 85 it named.

The packets carry trial style even without names. For example, treatment-emergent adverse event wording appeared in
27 of 60 Industry packets vs. 5 of 60 Academic/NIH. Both raters could infer sponsor type from design and reporting
conventions. Their judgments relied on the same information, so agreement between their estimates cannot bound
shared or differential classification bias. Its direction and size are unknown.

**Trial mix (post hoc, Amendment A3).**

| | Industry | Academic/NIH |
|---|---|---|
| Any phase 3 component | 35 of 60 | 11 of 60 |
| Randomized | 78% | 50% |
| Median enrollment | 218 | 94 |
| Median months from primary completion to article | 25.9 | 13.9 |
| P1 without a phase 3 component | 6/25 (24%) | 14/49 (29%) |
| P1 with a phase 3 component | 0/35 | 2/11 |

- Mantel-Haenszel odds ratio stratified by phase 3: 0.55 (0.20 to 1.55).
- Logistic model adjusted for phase 3, randomization and log enrollment: Industry odds ratio 0.50 (0.16 to 1.51),
  vs. 0.31 unadjusted.

With 22 events and a zero cell, exploratory adjustment attenuated the association, with considerable uncertainty. It
does not measure how much of the difference trial mix explains. The 60 pairs per group came from 46 distinct lead
sponsors each (largest cluster 4). Resampling by sponsor gave a P1 difference CI of -30.7 to -2.9 points.

## Results: registry results submission (side metric)

**Census.** Completed phase 2/3 trials with an actual primary completion date from 2019-01-01 to 2024-12-17 (at least
2 years before the cut-off): 8,019 Industry and 9,250 Academic/NIH.

**Definitions.**
- R1 = recorded first results submission no more than 365 days after primary completion.
- A month-only date counts as the last day of the month.
- 77 trials have a first submission dated before primary completion (39 Industry, 38 Academic/NIH). They count as
  within 365 days, and as day 0 in Kaplan-Meier. Counting only delays of 0-365 days gives 33.8% vs. 20.8%.
- Four Academic/NIH records show first posting before first submission.
- First submission is not first posting. Only 7.4% (Industry) and 7.5% (Academic/NIH) had results posted within 365
  days (exploratory).

| Subset | n (Ind / Acad) | Submitted within 365 days, Ind | Same, Acad | Difference (95% CI) | By cut-off, Ind / Acad | KM median days, Ind / Acad |
|---|---|---|---|---|---|---|
| All | 8,019 / 9,250 | 34.2% | 21.2% | +13.0 (11.7 to 14.4) | 65.4% / 41.7% | 677 / not reached |
| FDA-regulated-drug flag | 4,992 / 3,008 | 44.1% | 46.9% | -2.8 (-5.0 to -0.5) | 85.7% / 87.0% | 423 / 369 |
| Flag negative or missing | 3,027 / 6,242 | 17.9% | 8.8% | +9.1 (7.6 to 10.7) | 31.8% / 19.9% | not reached / not reached |
| No disposition (delay) date recorded | 6,719 / 9,060 | 40.4% | 21.5% | +18.8 (17.4 to 20.3) | 61.9% / 40.6% | 538 / not reached |
| Academic/NIH without industry collaborator | 8,019 / 7,455 | 34.2% | 19.1% | +15.1 (13.8 to 16.5) | 65.4% / 38.0% | 677 / not reached |
| Peptide-keyword flag | 313 / 318 | 41.9% | 29.6% | +12.3 (4.8 to 19.6) | 78.3% / 54.4% | 443 / 1,011 |
| Generic-keyword proxy | 258 / 1,712 | 18.2% | 20.5% | -2.3 (-7.0 to 3.2) | 50.8% / 39.4% | 1,143 / not reached |

Notes on the table:
- Log-rank p < 1e-15 for All and the FDA subset. Panel C of the figure shows the full-cohort curves.
- The Industry FDA-subset median is 422 days by the usual definition. The software returns 423 because of
  floating-point rounding exactly at 50%.

**Disposition dates.** A recorded disposition submission date was present for 16.2% of Industry trials and 2.1% of
Academic/NIH trials. Industry submissions cluster near three years (the step in panel C), and that cluster goes with
this marker. The study did not determine what was filed or whether it was granted, and does not claim causation.

**Legal reporting obligations were not evaluated.** The registry's FDA-regulated-drug field is an imperfect proxy,
and a negative or missing value does not establish exemption. These submission rates are not legal compliance rates,
and no trial is called non-compliant.

**Keyword flags** (frozen rules in `config/study_config.json`).
- Generic-keyword proxy. Requires at least one qualifying drug intervention, and a listed term (about 300 long-generic
  drugs) in the name or other names of every non-control drug intervention. Excludes trials with specified
  non-control intervention types (biologic, genetic, device, radiation, procedure, combination product). It does not
  verify every ingredient, patent status, market availability or repurposing. A drug entry naming several
  ingredients can qualify on one listed term (the referee counted 326 flagged trials with combination-like drug names).
- Peptide-keyword flag. Uses specified intervention types, a list of peptide drug names and a "-tide" suffix rule.
  Its sensitivity and specificity have not been established. An unaudited manual look at matched terms found one
  likely false-positive term (an oligonucleotide with a "-tide" name, 6 trials).

## Limitations

- Sponsor-type masking failed, and identity masking was not proven complete.
- Sponsor type is confounded with phase, size and design. The post hoc adjustment is small and imprecise.
- Automated linkage often chose a secondary article (39% of audited pairs unassessable). Only open-access articles
  were eligible.
- The primary test is fragile: one reclassification toward the null takes it above 0.05.
- The raters are language models, without a human gold standard. The referee re-graded positive grades only.
- Packets showed at most 6 primary outcomes and the first two participant-flow periods.
- Registry dates are used as recorded, including 77 submissions dated before primary completion.

## Files

- `PROTOCOL_FROZEN.md`, `FREEZE_MANIFEST.json`, `AMENDMENTS.md`: plan, hashes, changes.
- `prompts/`, `config/`: frozen rater and adjudicator prompts, referee prompts, keyword lists, seed.
- `code/`, `tests/`, `run_all.sh`: the pipeline and its tests.
- `results/summary.json`: every audit statistic, aggregates only.
- `results/side_metric.json`, `results/figure_data.json`, `results/privacy_scan.json`
- `figures/ctgov_pharma_vs_academic.png`
- `referee/REFEREE_R1_CODEX.md`, `referee/RESPONSE_R1.md`
- `private/`, `data/`: identifiers, packets, raw rater outputs. Git-ignored, never shared.

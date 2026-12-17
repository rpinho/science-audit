# Oncology and Alzheimer's clinical trials: printed arithmetic contradictions and how far up they reach

The question: in recent open-access clinical-trial papers in oncology and in Alzheimer's disease or dementia, what share
print at least one number that cannot be true given the numbers printed next to it, and how often does the worst one
reach the paper's primary or headline result?

This is unrefereed work done by AI agents, checked by one round of a blind AI referee. It has not been peer-reviewed. A
confirmed discrepancy is a printed internal contradiction: a typo, a mislabelled denominator, a copy slip between
abstract and table. It is never evidence of fraud or misconduct. No paper, author, journal, sponsor or trial is named
here, and per-paper results are not published.

**Floor, not ceiling.** Each prevalence counts only discrepancies that this audit *detected* under its definitions: the
frozen checks on machine-readable tables and text, plus a bounded reviewer scan of the abstract and primary-endpoint
material. Undetected contradictions (unreadable tables, the rest of the text, supplements) are not counted, so in that
sense the figures are floors. They are still estimates: sampling error and any false confirmations by the model
reviewers mean the estimate is not a guaranteed lower bound on the true share.

![Pyramid](figures/pyramid.png)

## What we found

| | Oncology | Alzheimer's / dementia |
|---|---|---|
| Candidates → analysis set | 13,642 → 1,000 (seeded random) | 858 → 837 (all usable) |
| Checkable papers (≥ 1 item the checker could test) | 613 (61.3%) | 520 (62.1%) |
| Raw checker flag rate, of checkable (Wilson 95% CI) | 29.9% (183), 26.4–33.6 | 27.9% (145), 24.2–31.9 |
| **KPI: ≥ 1 confirmed discrepancy, of checkable** | **69.0%**, 59.0–78.6 | **61.6%**, 51.3–71.9 |
| Tier 3: primary or headline result | 13.8%, 7.3–21.3 | 8.6%, 3.8–14.4 |
| · with 3a (direction, significance, ranking or conclusion could change) | 3.3%, 0.8–6.9 | 0.9%, 0.0–2.4 |
| · 3b only (headline value differs ≥ 10% or ≥ 2 pp; nothing else changes) | 10.5%, 4.7–17.5 | 7.7%, 3.1–13.4 |
| Tier 2: secondary, subgroup or adverse-event result | 20.9%, 12.9–29.5 | 18.0%, 10.5–26.5 |
| Tier 1: cosmetic or Table-1 baseline | 32.9%, 23.8–42.5 | 32.4%, 23.0–42.2 |
| Tier U: unassessable | 1.4%, 0.0–4.3 | 2.6%, 0.0–6.4 |
| Any confirmed item touching a primary/headline number, any tier | 48.9%, 38.4–59.6 | 34.2%, 24.9–43.9 |
| KPI over all analysis-set papers (denominator 1,000 / 837) | 42.3%, 36.2–48.2 | 38.3%, 31.9–44.7 |

Unless marked, intervals are the joint two-phase bootstrap (B = 10,000). Wilson and Clopper–Pearson intervals on the
Kish effective sample size are in `results/summary.json`; they agree with the bootstrap to within 1.5 points, except Tier U in oncology (Wilson 0.3–7.0). All
intervals condition on the final model labels: they carry sampling error, not rater error. Sources:
`results/corpus_flow.json`, `results/phase1.json`, `results/estimates.json`.

- **Most confirmed papers stop at Tier 1 or Tier 2.** Among confirmed papers (HT-weighted), oncology splits
  48% Tier 1, 30% Tier 2, 20% Tier 3, 2% U; Alzheimer's 53%, 29%, 14%, 4%.
- **Tier 3 is mostly 3b, and a third of it is p-values.** 12 of the 33 Tier 3 papers in the sample are Tier 3 only
  because a printed p-value differs by ≥ 10% from its own recomputation or from the same p printed elsewhere, with
  significance unchanged. The frozen rubric does not exclude p-values from 3b. Demoting those papers to Tier 2
  (post-hoc sensitivity S7) gives Tier 3 = 6.9% (2.7–12.1) in oncology and 7.0% (2.3–12.7) in Alzheimer's.
  Possible changes of direction or significance (3a) are rare: 3.3% and 0.9%.
- **Flagged papers nearly always hold a confirmed discrepancy, but not always the flagged one.** In 54 of 60 sampled
  flagged papers per cohort the final labels include at least one confirmed discrepancy (design-weighted: 95.0% of
  flagged oncology papers, 91.7% of Alzheimer's); this counts scan findings too, so it is descriptive. For the
  checker's own flags: 85 of 111 shown flag items were confirmed in oncology (76.6%, paper-clustered bootstrap
  64.2–87.4) and 80 of 131 in Alzheimer's (61.1%, 47.5–75.0). Three shown flag items per cohort sat in papers settled by
  rater agreement without an item-level ruling and are excluded. At most 4 flag items were shown per paper. Percentage
  flags held best in oncology (65/71) and least in Alzheimer's (47/81); the new subgroup-sum flags confirmed at 2/14 in
  oncology and 17/28 in Alzheimer's.
- **The checker misses most of what the reviewers find.** In the unflagged samples, 29 of 50 oncology papers and 25 of
  50 Alzheimer's papers had a confirmed discrepancy, almost all from the reviewer scan. Tier 1 was the largest tier
  among them (13 of 29 and 13 of 25). That is why the KPI is more than double the raw flag rate.
- **Where adjudicated confirmations come from.** Of 279 rulings confirmed by both adjudicators (counted per ruling, so
  the same discrepancy nominated by both raters counts twice, and items the raters already agreed on are not
  included), 260 were scan nominations and 19 were checker-listed items. The largest family is the same quantity
  printed with two different values in abstract, table or text: 63 of 134 rulings in oncology, 75 of 145 in
  Alzheimer's.

### How much rests on model judgment

Everything after the checker is model judgment. The checker chooses which items the reviewers see (flagged and
unflagged ones, verdicts hidden), and models verify and tier them. Restricted to those checker-listed items (S5), the
prevalence is 27.3% (23.0–32.2) in oncology and 20.9% (16.7–25.4) in Alzheimer's, with Tier 3 at 0.5% and 1.1%. S5 is
still model-verified, and scan nominations decided which papers went to adjudication. The other 40 points of the KPI
come from discrepancies two model families nominated in the abstract and primary-endpoint material and two
adjudicators from those families both confirmed.

## How a paper's final label was set

1. **Agreed (71 papers).** Rater A and Rater B gave the same paper outcome and neither reported a scan finding. The
   shared outcome is final. In 1 of these 71 the two raters reached the same positive outcome through different items.
2. **Adjudicated (149 papers).** The outcomes differed, or a rater reported a scan finding. Listed items on which A and
   B agreed (verdict and tier interval) were kept as they were. Every other listed item and every scan nomination went
   to both adjudicators, and it counts only if both confirmed it; its tier interval is the union of theirs.
3. **Sensitivity S8** requires, for every positive paper, at least one item confirmed by both raters or by both
   adjudicators: 69.0% / 13.8% (oncology) and 61.4% / 8.6% (Alzheimer's), any / Tier 3.

Rater agreement was moderate. On confirmed yes/no per paper: 73.6%, Cohen's κ 0.43. On the five outcomes: 52.3%,
κ 0.36; linear-weighted κ 0.37. Codex put 66 of 220 papers in Tier 3, Claude 17. The adjudicators agreed on the binary
confirm/not verdict in 83% (oncology) and 93% (Alzheimer's) of their 174 rulings per cohort
(`results/agreement.json`, `results/adjudication_stats.json`).

## Sensitivity (point estimates, percent of checkable papers)

| Analysis | Oncology any / Tier 3 | Alzheimer's any / Tier 3 |
|---|---|---|
| Main (frozen) | 69.0 / 13.8 | 61.6 / 8.6 |
| S1 uncertain-up promoted one tier | – / 24.2 | – / 14.4 |
| S2 Tier 3 restricted to 3a | – / 3.3 | – / 0.9 |
| S3 Tier U counted as Tier 3 | – / 15.2 | – / 11.3 |
| S4 Rater A (Claude) alone | 45.4 / 6.9 | 42.9 / 3.2 |
| S4 Rater B (Codex) alone | 73.2 / 27.8 | 58.4 / 20.5 |
| S_HIGH single-adjudicator confirmations counted | 76.0 / 18.6 | 64.8 / 10.9 |
| S5 checker-listed items only | 27.3 / 0.5 | 20.9 / 1.1 |
| S6 duplicate-value findings excluded | 48.4 / 7.6 | 51.5 / 4.0 |
| S7 p-value-only Tier 3 demoted (post-hoc) | 69.0 / 6.9 | 61.6 / 7.0 |
| S8 same-item agreement required (post-referee) | 69.0 / 13.8 | 61.4 / 8.6 |

Intervals for every row are in `results/estimates.json`.

## Method in one paragraph

[PROTOCOL_FROZEN.md](PROTOCOL_FROZEN.md) and [FREEZE_MANIFEST.json](FREEZE_MANIFEST.json) were written before any
full text was downloaded (13:05 UTC, 2026-12-17; zero XML on disk). PubMed was queried per year 2020–2026 for clinical
trial publication types in the PMC Open Access subset, oncology and Alzheimer's/dementia by MeSH major topic or title,
with the 10 papers matching both dropped. Oncology is the first 1,000 usable papers of 13,642 candidates in a seeded
random order (1,018 examined: 10 excluded article types, 5 protocol titles, 3 not in the bucket); Alzheimer's is all
837 usable of 858. Five deterministic checks ran on every paper: count vs percentage, GRIM/GRIMMER, test statistic vs
p, ratio vs CI vs p (reused unchanged from the released `trial_stats_audit_1215` checker; hashes in the manifest) and
a new exact subgroup-sum check. Per cohort, a stratified sample of 60 flagged and 50 unflagged papers was rated blind
by Claude Sonnet 5.5 and Codex. Each saw up to 6 items without the checker's verdict or the paper's stratum, verified
them, scanned the abstract and primary-endpoint material, and tiered every confirmed finding. Prevalence is a two-phase
Horvitz–Thompson estimate over the flag strata.

## Changes after the freeze

All are recorded in the manifest with timestamps and hashes. Before any rating: three bug fixes in the dossier
builder (D0a), a clarified adjudication routing rule (D0b), and scripts 06–08 and both briefs written and hashed
(D0c). During rating: a one-line note in both briefs that the lane's Python has scipy (D1), and batch locks for
parallel runs (D2). After unblinding: the p-value sensitivity S7 (D3). After the referee: completeness assertions,
sensitivity S8, paper-clustered and design-weighted flag verification, and these wording fixes (D4). The main
estimates did not change after unblinding.

## Limitations

- **Model judgment carries the KPI**, as above. No human checked the ratings. The orchestrating agent read the
  adjudicators' notes on all 33 Tier 3 papers after unblinding and found the recomputed contradictions consistent with
  the rubric, but that read was not blind.
- **3b is broad.** A 2 pp or 10% difference in a headline number is Tier 3 even when the conclusion stands. S2 (3a only)
  and S7 are sensitivity analyses on this, not bounds.
- **Small strata.** The subgroup-sum and statistic strata have 11–13 sampled papers each; exact per-stratum intervals
  are in `results/estimates.json`.
- **Corpus.** PubMed publication-type tags and title/MeSH terms define the cohorts; some secondary analyses of trials
  are included. 27 papers carry a JATS publication year before 2020 although PubMed dates them 2020 or later.
- **Interval conventions.** Wilson and Clopper–Pearson use the Kish effective size (fractional counts; Clopper–Pearson
  by beta quantiles) and fall back to the sampled n when the variance is zero. Over-all-paper intervals hold the
  checkable fraction fixed.
- The C5 subgroup-sum check is new and had no seeded control.

## Privacy and conduct

Paper-level identifiers (PMCIDs, PMIDs, DOIs, titles, authors, registry numbers) exist only in `private/` and `data/`,
both git-ignored. This file and `results/*.json` hold counts and rates only. `code/10_privacy_scan.py` scans every
non-hidden text file outside `private/`, `data/` and `.venv/` for generic DOI, PMCID, PMID, registry, e-mail and
article-URL patterns, and for exact matches of every PMCID, PMID, DOI, NCT number and author full name (longer than
6 characters) and every title of 4+ words (exact or any 8-word run) among the 1,837 papers. Images are not scanned;
the figure holds only aggregate labels. Result: 0 hits ([results/privacy_scan.json](results/privacy_scan.json)). A
positive control briefly planted one real PMCID and title in a temporary file inside `results/` (deleted at once);
the scanner caught both. Nothing was posted, pushed, uploaded or sent.

## Files

- `results/summary.json`: the numbers above. `results/phase1.json`: checker counts by check and year.
  `results/estimates.json`: all estimates, strata, sensitivity and flag verification. `results/agreement.json`,
  `results/adjudication_stats.json`, `results/validation_counts.json`, `results/corpus_flow.json`.
- `referee/`: the blind referee report and our response. `code/01`–`13`: pipeline in order; `tests/`: 141 tests (132
  inherited, 9 for C5).

## Credit

Data: the U.S. National Library of Medicine (PubMed, PMC Open Access). Methods: GRIM (Brown & Heathers 2017), GRIMMER
(Anaya 2016), statcheck (Nuijten et al. 2016), Altman & Bland (2011).

AI agents (Claude and Codex) did the analysis; I directed it. The referee was a separate blind Codex run.

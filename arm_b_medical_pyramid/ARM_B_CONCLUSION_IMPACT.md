# Arm B conclusion-impact pyramid: how far do the confirmed discrepancies reach?

Run by Claude (Opus 5.5) with Codex CLI as the second, independent rater, 2026-12-17 UTC. Revised the same day after an independent referee report (ACCEPT_WITH_EDITS); every change is logged in `RESPONSE_TO_REFEREE_CLAUDE.md`. Local research only: no outreach, posting, push or upload.

This file and `results/summary.json` hold aggregates only. No paper, journal-level result, identifier or blind ID appears here. Paper-level keys stay in `private/`. Every figure describes a *discrepancy in the published record*. None is a statement about intent.

**Input.** The 100 papers that the Arm B census (`census_v2_arm_b_claude/`, read-only, unchanged) graded `CONFIRMED_DISCREPANCY` on its primary endpoint E2_full. Across them, 188 finally-confirmed items were rated.

**Scope.** Residual v1-disjoint PMC open-access corpus:
- BMJ (961 items) and Lancet-family journals (411), plus 7 JAMA-family items; no NEJM valid bodies;
- 2018–2025;
- N_scan = 1,379 valid-body JATS items, of which 883 are JATS `research-article`.

This is the scope label proposed in the AGY review. "Premier medical journals" overstates the coverage.

## 1. The pyramid

Two-phase Horvitz–Thompson prevalence over all valid-body items (N_scan = 1,379). The primary classification uses the frozen rubric, logged deviation D1 (dual adjudication) and ruling D4 (§3.6). Intervals follow the rule in §2.3: the joint two-phase bootstrap (B = 20,000) for Tiers 1 and 2 and the headline, and the pooled Clopper–Pearson interval (exact under a binomial working model) for Tier 3 and Tier U.

```
                    ▲  TIER 3  primary or headline result affected   1.6 %  [0.4 – 4.2]   pooled CP
                   ▲▲▲
                  ▲▲▲▲▲  TIER 2  secondary result affected         13.8 %  [9.5 – 18.5]  joint bootstrap
                 ▲▲▲▲▲▲▲
                ▲▲▲▲▲▲▲▲▲  TIER 1  cosmetic or baseline only       16.7 %  [12.1 – 21.7] joint bootstrap
               ───────────
               any confirmed discrepancy (Arm B headline)         32.1 %  [26.1 – 38.2] joint bootstrap
               TIER U  unassessable                                0.0 %  [0 – 1.7]     pooled CP
```

**What this means:**
- About half of the papers with a confirmed discrepancy carry it only in a cosmetic slot or in baseline/descriptive numbers (Tier 1, 52 % of confirmed).
- Most of the rest affect a secondary, subgroup, harms or sub-threshold result (Tier 2, 43 %).
- A small group affects the primary or headline result (Tier 3, 5 papers, 5 % of confirmed, about 1.6 % of all scanned items).
- In 4 of the 5 Tier 3 papers the problem is a headline number that is wrong by ≥ 10 % relative or ≥ 2 pp, while the direction and significance stand (rubric 3b).
- **Strict final classifications:** 1 paper has a plausible resolution that changes direction, significance, a stated ranking or the conclusion (3a). That paper is not a JATS `research-article`, so the strict 3a count among research articles is 0. That zero is not a demonstrated absence. The pooled binomial interval for strict 3a is 0.01–2.61 % of all items and 0–2.63 % of research articles. Four further research articles had a disputed 3a rating (§5, S2b).

**How fragile the Tier 3 figure is.** It is the least stable number here. Before ruling D4 it was 2.0 % (6 papers). It moves to about 4.9 % if either of these is resolved upward:
- the papers where the two adjudicators split;
- the papers carrying an `uncertain_up` flag.

Rater B's tiers alone give 6.9 %. §5 has the details. Quote it as a range across the specified classification scenarios: **about 1.6 % (primary) to 7 % of all items, and 1.7 % to 10 % of research articles**. These are ranges across classification scenarios, not confidence intervals. Each scenario also carries its own sampling interval.

## 2. Prevalence by tier

### 2.1 All valid-body items (N_scan = 1,379)

| Tier | N̂ | Prevalence | Joint bootstrap 95 % CI | Pooled CP 95 % CI (binomial working model) | Census bootstrap 95 % CI | Wilson (frozen conv.) | CP (frozen conv.) |
|---|---:|---:|---|---|---|---|---|
| **Tier 3**: primary or headline result affected | 21.58 | **1.56 %** | 0.14–3.40 | 0.44–4.23 | 0.26–3.31 | 1.03–2.37 | 1.00–2.41 |
| **Tier 2**: secondary result affected | 190.18 | **13.79 %** | 9.49–18.48 | 9.62–19.02 | 9.86–18.16 | 12.07–15.71 | 12.00–15.71 |
| **Tier 1**: cosmetic or baseline only | 230.80 | **16.74 %** | 12.05–21.72 | 12.20–22.25 | 12.37–21.54 | 14.86–18.80 | 14.82–18.83 |
| **Tier U**: unassessable | 0.00 | **0.00 %** | 0.00–0.00 | 0.00–1.73 | 0.00–0.00 | 0.00–0.28 | 0.00–0.27 |
| Tier 2 + 3 (a result is affected) | 211.75 | **15.36 %** | 10.85–20.27 | 10.96–20.76 | 11.43–19.72 | 13.55–17.35 | 13.51–17.39 |
| Any confirmed (Arm B headline) | 442.55 | **32.09 %** | 26.12–38.19 | 26.10–38.63 | 26.42–37.77 | 29.68–34.60 | 29.66–34.66 |

### 2.2 JATS `research-article` only (N = 883)

| Tier | N̂ | Prevalence | Joint bootstrap 95 % CI | Pooled CP 95 % CI (binomial working model) | Census bootstrap 95 % CI | Wilson (frozen conv.) | CP (frozen conv.) |
|---|---:|---:|---|---|---|---|---|
| **Tier 3**: primary or headline result affected | 14.79 | **1.68 %** | 0.11–3.95 | 0.40–5.35 | 0.34–3.68 | 1.01–2.75 | 0.95–2.79 |
| **Tier 2**: secondary result affected | 180.24 | **20.41 %** | 14.20–27.18 | 14.30–27.83 | 14.40–26.42 | 17.88–23.20 | 17.77–23.20 |
| **Tier 1**: cosmetic or baseline only | 211.81 | **23.99 %** | 17.41–30.99 | 17.48–31.67 | 17.98–30.66 | 21.29–26.91 | 21.23–26.97 |
| **Tier U**: unassessable | 0.00 | **0.00 %** | 0.00–0.00 | 0.00–2.63 | 0.00–0.00 | 0.00–0.43 | 0.00–0.42 |
| Tier 2 + 3 (a result is affected) | 195.02 | **22.09 %** | 15.70–29.00 | 15.77–29.64 | 16.08–28.10 | 19.47–24.94 | 19.39–24.97 |
| Any confirmed (Arm B headline) | 406.83 | **46.07 %** | 38.00–53.95 | 37.92–54.41 | 38.73–53.42 | 42.81–49.37 | 42.77–49.45 |

**The tier sums check out.** Tier counts add to the any-confirmed N̂ exactly, in both domains. The any-confirmed rows reproduce the Arm B headline (32.09 %, 26.12–38.19) and the AGY research-article figure (46.07 %, 38.00–53.95).

### 2.3 Which interval to quote

The opening figure and this section use one rule:
- **Tiers 1 and 2, Tier 2 + 3 and any-confirmed: the joint two-phase bootstrap.** This is the frozen `compute_single_kpi_v2.joint_two_phase_bootstrap`, run per tier with B = 20,000 and seed 20261217. It is the same convention as the Arm B headline. It randomizes the phase-1 census through a multinomial term that a census does not strictly need. It resamples unflagged outcomes binomially, with no finite-population correction. Both features tend to widen it.
- **Tier 3, Tier U and strict 3a: the pooled Clopper–Pearson interval.** The flagged strata (41 and 33 items) were audited completely, so their counts are held fixed. The unflagged sample (n = 200 of 1,305) is treated as one binomial sample, and its Clopper–Pearson interval is scaled to the stratum size. The interval is exact under that binomial working model. The real sample was a family-stratified draw without replacement (§2.4), so its coverage for the actual design is approximate. It omits the finite-population correction, which tends to widen it. It is quoted for these rows because, with counts of 5 and 0, percentile bootstraps are unstable and at zero they collapse to [0, 0].
- **Census bootstrap (secondary check).** A finite-population Rao–Wu rescaled bootstrap, joint across tiers. It holds the census strata fixed and applies the finite-population correction to the unflagged stratum, treated as one pooled draw without replacement. It is narrower than the joint bootstrap for that reason.
- **Wilson and Clopper–Pearson (frozen convention).** These treat N̂ as an observed count and ignore phase-2 variance, so they are too narrow. They are shown for continuity only.

### 2.4 Weights: pooled expansion versus the family-stratified design

The unflagged sample was allocated by journal family: frame/audit sizes 915/140 (BMJ), 384/59 (Lancet family) and 6/1 (JAMA family). The reported rates use the Arm B headline's approximations:
- **All items:** a pooled expansion weight of 1,305 / 200 for every unflagged unit.
- **Research articles:** the estimate calibrates to the known unflagged research-article count (812) using its realized sample count (127).

Applying the design's own family-specific inverse inclusion probabilities instead gives:

| Outcome | All items: reported | All items: family weights | Research: reported | Research: family weights |
|---|---:|---:|---:|---:|
| Tier 3 (primary, with D4) | 1.56 % | 1.56 % | 1.68 % | 1.71 % |
| Tier 3 before D4 | 2.04 % | 2.04 % | 2.40 % | 2.45 % |
| Tier 2 + 3 | 15.36 % | 15.32 % | 22.09 % | 22.45 % |
| Any confirmed | 32.09 % | 32.07 % | 46.07 % | 46.90 % |

The weighting choice moves the research-article figures by up to 0.8 points and the all-item figures by less than 0.1 point. The family-weighted figures are points only. Their intervals are not computed here.

### 2.5 Tier mix among confirmed papers (HT-weighted, all items)

| Tier | Share of confirmed | Census bootstrap 95 % CI |
|---|---:|---|
| Tier 1 | 52.2 % | 41.6–62.4 |
| Tier 2 | 43.0 % | 32.6–53.5 |
| Tier 3 | 4.9 % | 0.8–9.9 |
| Tier U | 0.0 % | — |

The research-article domain gives nearly the same mix: 52.1 % / 44.3 % / 3.6 % / 0 %.

**Raw counts among the 100 confirmed papers** (unweighted): 54 Tier 1, 41 Tier 2, 5 Tier 3, 0 Tier U. Before ruling D4: 53 / 41 / 6 / 0.

| Stratum | Papers | Tier 1 | Tier 2 | Tier 3 |
|---|---:|---:|---:|---:|
| Core-flagged | 33 | 20 | 11 | 2 |
| Header-only | 5 | 2 | 3 | 0 |
| Unflagged sample | 62 | 32 | 27 | 3 |

**Scanner flagging and impact: inconclusive.** Tier 3 papers make up 2 of 41 core-flagged items (4.9 %, exact CP 0.6–16.5 %) and 3 of 200 sampled unflagged items (1.5 %, 0.3–4.3 %). Before ruling D4 the unflagged count was 4 of 200 (2.0 %, 0.6–5.0 %). Fisher's exact test gives p = 0.20 (0.27 before D4). The counts are too sparse to show a difference or to rule one out.

The single paper with 25 order-only reversed-bound items, which is the whole of the Arm B "order-only" sensitivity, is Tier 1.

## 3. Method

### 3.1 Inputs

For each of the 100 E2-confirmed papers, `code/01_extract_dossiers.py` reproduces the Arm B reconcile rule (`04a_reconcile.py`) to recover the finally-confirmed items:
- where primary and sub-check agree, that verdict;
- otherwise the third tie-break verdict;
- otherwise the sub-check verdict.

It then builds a blinded dossier from:
- the item's location and printed fragment;
- the confirming evidence from the earlier reviewers;
- the live NCBI PMC XML abstract;
- auto-extracted "primary outcome" sentences;
- the affected table's caption, header, rows and footnote;
- the path to the blinded full-text packet.

What was excluded or masked:
- **Not rated:** UNRESOLVED items (50 items, in 33 of the papers) and the E3 incidental findings, which Arm B quarantines from the KPI. 26 of the 100 papers also carry an E3 finding.
- **Masked from raters:**
  - bibliographic metadata: journal, DOI, PMC ID and PubMed ID;
  - Arm B stratum;
  - scanner check names;
  - the item's route to confirmation.
- **Not masked:** registry references inside the article text, such as trial or review registration numbers in the abstract or methods. Registry-like strings occur in 37 of the 100 dossiers and 41 of the 100 packets. No dossier or packet contains its own paper's DOI, PMC ID or PubMed ID. The rater and adjudicator briefs required local files only, with no web access. A rater model could still recognise a registry number.

### 3.2 Rubric, frozen before rating

`RUBRIC_FROZEN.md` defines the four tiers and the item → paper decision rule. Its SHA-256 (`fcb672be…`) was written to `FREEZE_MANIFEST.json` at 2026-12-17T02:04:18Z, before either rater started. It was re-verified unchanged afterwards, including after this revision.

**The tiers.** The reader-facing labels used here are shown first; the rubric's internal names are unchanged.
- **Tier 3, primary or headline result affected** (`TIER_3_PRIMARY_CONCLUSION_OR_DIRECTION_AFFECTED`), a non-cosmetic item that meets either:
  - **3a:** a plausible resolution changes the direction, significance, stated ranking or conclusion of the primary result, or of a headline result the conclusion relies on;
  - **3b:** the item sits in the primary or headline result and the conflicting values differ by ≥ 10 % relative or ≥ 2 pp.
- **Tier 2, secondary result affected:** a non-cosmetic item in any other outcome result, or a sub-threshold primary or headline item.
- **Tier 1, cosmetic or baseline only:** cosmetic (the intended value is unambiguous from the paper), or confined to baseline/descriptive numbers.
- **Tier U, unassessable:** cannot be bounded to two adjacent tiers.

Most Tier 3 papers are 3b, where direction and significance stand. That is why the reader-facing label says "primary or headline result affected" rather than "conclusion or direction".

**Combining items into a paper tier.** Each item gets an interval [lo, hi]. The paper takes [max lo, max hi]. If the paper interval spans adjacent tiers, it gets the lower tier with an `uncertain_up` flag. If it spans Tier 1 to Tier 3, it is Tier U.

### 3.3 Two independent blind raters

- **Rater A:** Claude (Opus 5.5) subagents, five batches of 20.
- **Rater B:** Codex CLI (OpenAI, high reasoning), five batches of 20.

Using two model families keeps the raters' errors less correlated. Each rater read the rubric, every dossier, and the packet for each paper, and did its threshold and significance arithmetic in Python. Neither saw the other's output.

Both raters followed the mechanical decision rule: 100 / 100 of their stated paper tiers match their own item intervals.

### 3.4 Agreement (paper-level tier, n = 100)

| Measure | Value |
|---|---|
| Raw agreement | **80 / 100 (80.0 %)** |
| Cohen's κ, unweighted (4 categories) | **0.656** (paper bootstrap 95 % CI 0.534–0.777) |
| Linear-weighted κ, tiers 1 < 2 < 3 (no U used by either rater) | **0.707** (0.601–0.807) |
| κ, Tier 3 vs rest | 0.451 (raw agreement 88 %) |

Cross-tab (rows = Rater A, columns = Rater B):

| | B: 1 | B: 2 | B: 3 |
|---|---:|---:|---:|
| **A: 1** | 50 | 7 | 1 |
| **A: 2** | 1 | 24 | 11 |
| **A: 3** | 0 | 0 | 6 |

**The disagreement is directional.** In 19 of the 20 disagreements Rater B (Codex) chose the higher tier; the one exception is a 2-versus-1 case. Codex rated 18 papers Tier 3 and Claude rated 6. Both raters agreed on the same 6 papers as Tier 3. The usual point of dispute was whether a number counts as a "headline" result. Typical cases:
- a Results-prose figure;
- a secondary row in a table that the abstract summarises;
- a replication cohort;
- a regional breakdown under a national headline.

### 3.5 Adjudication of all 20 disagreements (deviation D1)

The rubric specified one adjudicator. That design was changed after the initial ratings were in and before any adjudication began, and the change is logged as deviation D1. A single adjudicator from either model family could not separate evidence from model-family preference, given how directional the disagreement was. So every disagreement went to two blind adjudicators:
- **Adjudicator C:** Claude;
- **Adjudicator D:** Codex.

Each saw "Rating X / Rating Y" in seeded random order. The final rule was fixed in advance:
- if C and D agree, their tier stands;
- if they split, the lower tier is taken with `uncertain_up`, and the higher tier is carried as sensitivity S4.

| | Count |
|---|---|
| C and D agree | 11 / 20 (10 → Tier 2, 1 → Tier 1) |
| C and D split | 9 / 20 (7 at Tier 2 vs 3; 2 at Tier 1 vs 2) |
| Final tier equals Rater A's / Rater B's | 15 / 5 |
| C sided with Rater A / Rater B | 14 / 6 |
| D sided with Rater A / Rater B | 7 / 13 |

**Each adjudicator leaned toward its own model family's rater.** That is the main threat to the Tier 3 point estimate. The tie rule (lower tier) is conservative toward Tier 3, and §5 shows how far Tier 3 moves without it.

No disagreement ended at Tier 3. All 5 final Tier 3 papers are ones both raters independently rated Tier 3.

### 3.6 Ruling on two edge cases (deviation D4, after the referee report)

The referee corroborated three of the five 3b-only Tier 3 calls and asked for an explicit ruling under the frozen rubric on the other two. The lead analyst made the ruling after unblinding. The rubric text was not changed. The full reasoning, with the packet evidence, is in `private/ratings/rulings_D4.json`.

- **Arithmetic case: moved to Tier 1 (cosmetic).** A headline ratio is printed with two component values. One component does not match the ratio. The stated ratio, the table totals and the prose aggregates all agree on a single corrected value for that component at the displayed precision. Only the one printed component conflicts. The rubric calls an item cosmetic when "the paper itself makes the intended value unambiguous, so a careful reader would not be misled about any result". Decision rule 3 asks raters to prefer the paper's own statements. Keeping the printed component would need the ratio, the table and the prose all to be wrong. The headline comparison itself is unaffected. Cosmetic items are Tier 1 anywhere in the paper, including the primary result. The paper had one rated item, so it moves from Tier 3 to Tier 1.
- **Point-outside-interval case: stays Tier 3 (3b).** A headline estimate is printed outside its own interval, and the same values appear in two places. The rubric defines a plausible resolution as "deciding which one is right". The two conflicting printed values are the estimate and the interval bound it exceeds. If the estimate is right, the bound must move. If the bound is right, the estimate must move. Either way a headline value moves by more than 2 pp, which meets 3b. The repair assumption (one printed field is right) is the rubric's own definition, not an added one. A repair in which both fields are wrong could be sub-threshold, but it falls outside that definition. Nothing in the paper says which field is intended, so the item is not cosmetic. The second item in that paper is a small percentage-point gap against a zero bound. The rubric does not define the reference for a relative difference at zero, so that item is carried as [2, 3] and is not decisive. The paper tier rests on the first item.

Effect: Tier 3 falls from 6 papers to 5, and from 2.04 % to 1.56 % of all items (2.40 % to 1.68 % of research articles). The pre-ruling result is kept as sensitivity S6. The ruling analyst is from Rater A's model family. Here the ruling went against both raters' original call.

## 4. What the tiers contain (aggregate description)

**Tier 3 (5 papers).** Four are 3b and one is 3a + 3b. The patterns:
- a headline quantity printed differently in the abstract and in the results table, beyond the 10 % relative or 2 pp threshold;
- a headline estimate printed outside its own interval, by more than the threshold;
- a headline count in the abstract that disagrees with the table.

In the four 3b papers, every plausible resolution leaves the direction and significance of the primary result intact. The one strict 3a paper is a non-research JATS item: its reported counts contradict a ranking stated in its interpretation.

**Tier 2 (41 papers).** Confirmed contradictions in:
- secondary outcomes;
- subgroup, regional or less-adjusted model rows;
- harms tables;
- outcome rates cross-classified by a covariate;
- Results-prose figures that the abstract does not repeat.

Eight carry `uncertain_up`: a reasonable reader could treat the affected number as headline. Seven of the eight are Tier 2/3 adjudicator splits, and in four of those the higher-tier rating included 3a (§5, S2b).

**Tier 1 (54 papers).** These counts use the two raters' item flags on the 53 papers that were Tier 1 before ruling D4:
- **All items cosmetic (both raters):** 24 papers. Examples: reversed-order bounds, dropped minus signs where the direction is stated elsewhere, and % slips of ≤ 2 pp with k and N printed.
- **All items baseline or descriptive (both raters):** 23 papers. Examples: Table 1 k/N mismatches, cohort descriptions and flow counts.
- **One paper is in both groups.**

Requiring both raters to mark every item baseline-only, and neither to mark every item cosmetic, gives 19 baseline papers. The earlier draft's figure of 18 used a stricter rule: neither rater marked any item cosmetic. The rest are mixed, or the raters label the sub-type differently. The 54th paper is the arithmetic case moved by ruling D4. It is cosmetic by that ruling, although both raters had flagged it as non-cosmetic. Twelve Tier 1 papers carry `uncertain_up`.

**Tier U (0 papers).** No item was unassessable once the packet was read. The pooled CP upper 95 % bound is 1.7 % of all items (2.6 % of research articles).

## 5. Sensitivity analyses (all items, N = 1,379)

Points with the joint bootstrap 95 % CI. The pooled CP interval is added where the count is small or zero.

| Scenario | Tier 3 | Tier 2 + 3 |
|---|---|---|
| **Primary: frozen rubric + logged deviation D1 (adopted after the initial ratings, before adjudication) + ruling D4** | 1.56 % (0.14–3.40; pooled CP 0.44–4.23) | 15.36 % (10.85–20.27) |
| S1: every `uncertain_up` paper promoted one tier | 4.95 % (2.26–7.98) | 19.03 % (14.00–24.25) |
| S2: Tier 3 restricted to strict 3a (direction/significance/ranking/conclusion) | 0.47 % (pooled CP 0.01–2.61) | — |
| S2b: strict 3a plus the 4 split papers whose higher rating included 3a | 2.37 % (0.47–4.72) | — |
| S3: Tier U → Tier 1 / → Tier 3 | unchanged (no Tier U) | unchanged |
| S4: adjudicator splits resolved to the higher tier | 4.88 % (2.16–7.88) | 16.30 % (11.62–21.23) |
| S5a: Rater A (Claude) alone | 2.04 % (0.48–4.03) | 14.26 % (9.89–19.01) |
| S5b: Rater B (Codex) alone | 6.91 % (3.72–10.44) | 16.37 % (11.69–21.31) |
| S6: before ruling D4 (both raters' Tier 3 call kept) | 2.04 % (0.48–4.03; pooled CP 0.66–4.92) | 15.83 % (11.20–20.72) |
| Any rated item touches the primary/headline result, any tier | 13.83 % (9.41–18.52) | — |

S2b and S6 were added after the referee report, as was the pooled CP column for sensitivity rows (deviation D5). S2b is a classification-sensitivity point, not a pre-specified analysis.

For research articles (N = 883), Tier 3 is:

| Scenario | Tier 3 |
|---|---|
| Primary (D1 + D4) | 1.68 % (pooled CP 0.40–5.35) |
| S1 | 6.86 % |
| S4 | 6.74 % |
| S5a | 2.40 % |
| S5b | 9.75 % |
| S6 (before D4) | 2.40 % |
| S2: strict 3a | 0 % (pooled CP 0–2.63) |
| S2b: strict plus disputed 3a | 2.90 % |

**Reading this table:**
- **Tier 2 + 3 is stable across the classification scenarios.** It stays at 14–19 % in every scenario: about one item in six or seven carries a confirmed discrepancy in some reported result.
- **Tier 3 depends heavily on classification.** The scenarios span about 1.6 % to 7 % of all items, and 1.7 % to 10 % of research articles. These are ranges across specified classification scenarios. Each scenario point also has its own sampling interval. The available comparisons do not quantify how much of the total uncertainty is sampling and how much is classification.
- **Strict 3a findings are rare, but the research-article zero is uncertain.** The strict final classifications give 1 paper (0.47 % of all items) and 0 research articles. The pooled binomial upper bound for research articles is 2.63 %. Counting the four disputed 3a ratings gives 2.37 % of all items and 2.90 % of research articles.

## 6. Limitations

1. **Every rater and adjudicator is an AI model.** κ = 0.66 measures agreement between two model families, not accuracy against a human panel. Each adjudicator favoured its own family's rater, so the Tier 3 point estimate depends on the conservative tie rule; §5 bounds it.
2. **Tier 3 rests on 5 papers.** Its relative precision is low. Use the pooled CP interval and the §5 scenario range, not the point alone.
3. **Post-hoc ruling.** Ruling D4 was made by the lead analyst after unblinding and after the referee report. It applies the frozen rubric text and is documented in full, but it was not blind. S6 reports the result without it.
4. **Primary outcome identification.** Where a paper names no primary outcome (cohort studies, analyses, essays), the "headline" was taken from the abstract, as the rubric specifies. Different readers could draw that line differently. This is the main source of rater disagreement.
5. **Plausible resolutions are single-value repairs.** The rubric's definition assumes one printed value is right. Where both conflicting values could be wrong, a smaller repair is possible; §3.6 records one such case.
6. **Conditional on Arm B.** Tiers are assigned to discrepancies that Arm B already confirmed. Arm B's own limits carry over:
   - XML, not PDF;
   - no supplements;
   - AI reviewers;
   - its literal rubric.

   UNRESOLVED items and E3 incidental findings were not rated. An E3 finding could reach further than the in-scope item it accompanies.
7. **Scope.** BMJ (961 of 1,379 items, about 70 %), the Lancet family (411) and the JAMA family (7 items, under 1 %). NEJM has no valid bodies in the frame. The all-items domain includes 496 non-research JATS items.
8. **Design approximations.** These follow the Arm B headline:
   - the unflagged sample was family-stratified, but the estimates use the pooled expansion (200 / 1,305; for research articles, calibrated to the known domain count). §2.4 shows that family-specific weights change the points by at most 0.8 points;
   - the pooled CP interval is exact only under a binomial working model for the pooled unflagged sample;
   - the frozen joint bootstrap includes a phase-1 multinomial term that a census does not strictly need, and it has no finite-population correction for the unflagged stratum.
9. **Blinding was of bibliographic metadata only.** Registry numbers in the article text were left in place (§3.1).

## 7. Reproducibility and privacy

**Code.** The code in `code/` runs in order:
- `01_extract_dossiers.py`
- `02_agreement.py`
- `04_finalize.py` (applies ruling D4 from the private ruling file and keeps the pre-ruling tier)
- `03_estimate.py`
- `06_build_summary.py`
- `05_privacy_scan.py`

Python is the repository `.venv` (numpy 2.5.4, scipy 1.18.1). Re-running steps 04 → 03 reproduces the pre-referee figures exactly as sensitivity S6, with the same seeds.

**Hashes and frozen code.**
- The frozen estimator `compute_single_kpi_v2.py` is imported read-only. Its SHA-256 is asserted against the value in the Arm B manifest.
- Input SHA-256s are in `results/summary.json`.
- Freeze, deviation and ruling hashes are in `FREEZE_MANIFEST.json`.
- The pre-referee outputs are kept unchanged in `private/pre_referee_v1/`.

**Read-only inputs.** No file in `census_v2_arm_b_claude/` was written. The Arm B privacy-gate wrapper writes a temporary file into that tree, so it was not reused. A standalone scanner was written instead.

**Privacy scan.** `results/privacy_scan.json` is an automated zero-identifier scan of this file, `results/summary.json`, `RUBRIC_FROZEN.md`, `FREEZE_MANIFEST.json` and `RESPONSE_TO_REFEREE_CLAUDE.md`. It checks for:
- all 13,570 DOIs, 8,171 PMC IDs and 5,886 PubMed IDs in the Arm B frame and exclusion union;
- 1,697 full normalised titles of at least 20 characters, plus every 40-character window of the 100 confirmed titles;
- about 15,000 author surnames of at least 6 characters from the 274 audited XMLs;
- packet IDs, blind IDs, selected trial-registry formats and private file names;
- the k/N fractions and "estimate (lo to hi)" strings in the rated items' claims and evidence, and the first 30 normalised characters of each claim.

**Coverage limits.** The scanner does not check:
- surnames shorter than 6 characters;
- surnames that are statistical eponyms or ordinary English words (these are listed, not counted);
- numeric fragments in other formats;
- claim text beyond each claim's opening;
- registry formats outside its list;
- paraphrase, or re-identification from a combination of described features.

The referee's independent check, with every title window, full-name variants and registry and key formats, also found zero paper-level identifiers in the public files.

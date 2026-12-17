# Protocol (frozen): Oncology & Alzheimer's clinical-trial arithmetic and conclusion-impact pyramid audit

Version `oa_pyramid_protocol_v1.0`. Frozen on 2026-12-17 before any full-text XML was downloaded, parsed or read.
Its SHA-256 and the SHA-256 of every script named below are recorded in `FREEZE_MANIFEST.json` at freeze time.
Later changes are deviations: dated, with a reason, recorded in `FREEZE_MANIFEST.json`, and reported in the write-up.
Before the freeze, only count-only PubMed `esearch` calls (no records, no full text) were made, to size the cohorts
(oncology ≈ 13,652 candidates, Alzheimer's/dementia ≈ 868, overlap 10).

## Question (one sentence)

In recent open-access human clinical-trial papers in oncology and in Alzheimer's/dementia, what share print at least
one number that cannot be arithmetically true given the numbers printed next to it, and how far up each paper's chain
of inference (baseline, secondary result, primary/headline result) does the worst such contradiction reach?

A confirmed discrepancy is a printed internal contradiction. It may be a typo, a mislabelled denominator or a
transcription slip. It is never treated as evidence of misconduct, and no paper, author, journal, sponsor or trial is
named in any output outside `private/`.

## Single KPI per disease domain

**KPI (per domain):** two-phase Horvitz–Thompson prevalence, among *checkable* papers, of papers with ≥ 1
blind-confirmed printed arithmetic discrepancy, with Wilson, Clopper–Pearson and bootstrap 95% CIs. It is a **floor,
not a ceiling**: it counts only contradictions that the frozen checks can see in machine-readable XML, plus those found
in the bounded reviewer scan below. The pyramid decomposes the KPI into Tiers 1, 2, 3 (3a, 3b) and U.

## Cohorts and data

- Source: PubMed E-utilities (`esearch`, ≤ 3 requests/s, no key) → NCBI idconv (PMID→PMCID) → JATS XML, latest
  version, from the public `pmc-oa-opendata` S3 bucket. Licence and retraction flag from the bucket's metadata JSON.
- Shared filter (each publication year 2020…2026 queried separately to stay under the 9,999 `esearch` cap):
  `TRIAL AND <year>[dp] AND "pubmed pmc open access"[filter] EXCL`, with `TRIAL` = clinical trial publication types
  (clinical trial; randomized controlled trial; controlled clinical trial; pragmatic clinical trial; clinical trial
  phase I–IV; equivalence trial) and `EXCL` = NOT protocol/review/systematic review/meta-analysis/comment/editorial/
  letter/retracted publication/erratum, NOT animal-only. Exact strings: `code/common.py`.
- **Oncology:** neoplasms[majr] or a cancer term in the title (cancer*, tumor*, tumour*, carcinoma*, neoplas*,
  lymphoma*, leukemia*, leukaemia*, myeloma*, melanoma*, sarcoma*, glioma*, glioblastoma*, mesothelioma*, oncolog*,
  metasta*, malignan*).
- **Alzheimer's/dementia:** "alzheimer disease"[majr] or dementia[majr] or alzheimer*/dementia* in the title.
- **Non-overlap:** PMIDs matching both domain filters are dropped from both cohorts.
- **Order and target:** within each cohort, PMCIDs are ordered by `sha256("20261217:<PMCID>")`. XMLs are fetched in
  that order and the analysis set is the first `N_target` *usable* papers: oncology `N_target = 1,000`;
  Alzheimer's `N_target = 1,000` (i.e. every usable paper if fewer exist).
- **Usable:** XML present; `<body>` with ≥ 1 paragraph or table; not flagged retracted; JATS `article-type` not a
  review, editorial, letter, correction, retraction, case report, commentary, reply, news, abstract or similar
  (`code/02_fetch_xml.py`); title not a protocol/design paper (`protocol`, `design and rationale`, `study design`,
  `statistical analysis plan`). Every exclusion is counted by reason.

## Phase 1: deterministic checks (census of the analysis set)

C1–C4 are reused **unchanged** from the released `trial_stats_audit_1215` lane (`code/checks.py`, `code/extract.py`,
`code/integer_vars.py`; their SHA-256s are in the manifest and match that lane's released code). Their rules,
rounding model and controls are documented in that lane's `FREEZE.md` and `AMENDMENTS.md`. In short:

- Rounding model: a printed value with d decimals stands for [x − 0.5·10⁻ᵈ, x + 0.5·10⁻ᵈ] or truncation [x, x + 10⁻ᵈ).
- **C1** test statistic (t, F, χ², r, z with df) vs its printed p (statcheck rules).
- **C2** count vs percentage "k (p%)" / "k/N (p%)" against the column group size. Flag tier **T2**: no whole-number
  denominator between k and the printed N reproduces p (any amount of missing data allowed), or k > N.
- **C3** GRIM / GRIMMER for means (SD) of whitelisted whole-number scales; T2 allows 20% missing data.
- **C4** ratio (OR/RR/HR/IRR) vs its 95% CI vs its p (Altman–Bland, factor 2.5 tolerance; estimate outside CI).
- **C5 (new, `code/subgroup.py`, tests `tests/test_subgroup.py`) subgroup sums.** C5a: in a table whose single
  group-size header row has one Total/Overall column and ≥ 2 other group columns, the group sizes must split, left to
  right, into contiguous blocks that each sum exactly to the total. C5b: in tables where the groups partition the
  total exactly, each row whose cells are all "k (p)" counts must have group counts summing exactly to the total count
  (and printed denominators to the total denominator). Guards: nested group-size headers, p-value / difference /
  missing / excluded columns, row-percentage and pharmacokinetic tables, and mean-like rows are skipped.

**Item checkable:** C1/C4 verdict ok or INCONSISTENT; C2/C3 ok, T1 or T2; C5 ok or MISMATCH.
**Paper checkable:** ≥ 1 checkable item. **Flag families:** PCT = C2 T2 or C3 GRIM/GRIMMER T2; SUM = C5 MISMATCH;
STAT = C1 or C4 INCONSISTENT. **Raw flag:** checkable paper with ≥ 1 flag item.

**Phase-1 strata (priority order):** F1_PCT (any PCT flag); else F2_SUM; else F3_STAT; else U_UNFLAGGED (checkable,
no flag); NC (not checkable, outside the KPI denominator, counted). Reported per cohort: analysis-set size, scan
errors, checkable count and rate, raw flag rate among checkable and among all (Wilson + Clopper–Pearson), papers with
each family, item counts per check, by year. **Caps/truncations** are logged: the oncology analysis set is a random
1,000 of the candidate list; phase 1 has no item cap; phase 2 shows at most 6 items per paper (below).

## Phase 2: blind verification + conclusion-impact pyramid

**Sample (per cohort, seed 20261217, `code/05_sample.py`).** Flagged: census if F1+F2+F3 ≤ 60; otherwise 60 papers,
each non-empty flagged stratum first gets min(N_h, 8), the rest in proportion to N_h (largest remainder, capped at N_h).
Unflagged: simple random sample of min(50, N_U). Within strata, order by `sha256("20261217:<stratum>:<PMCID>")`.

**Dossiers (blind).** Each sampled paper gets a random blind ID (OA100–OA999), a blinded packet (tables first, then
abstract and body; title, authors, affiliations, references, funding/COI/ethics sections removed; trial-registry
numbers, DOIs, URLs, e-mails and PMC/PubMed IDs masked) and K ≤ 6 items: for flagged papers up to 4 flag items
(round-robin across flag families, seeded) plus checkable non-flag items to fill to 6; for unflagged papers up to 6
checkable items (round-robin across checks). Item order is shuffled. Raters see each item's location, printed
fragment and check family only — **never the checker's verdict, the stratum or whether the paper was flagged**.

**Raters.** Two independent model families, neither seeing the other's output:
Rater A = Claude (headless `claude -p`, Sonnet 5.5); Rater B = Codex CLI (`codex exec`, default model).
Same frozen brief (`private/RATER_BRIEF.md`, hashed before any rating) and the rubric below. Local files only.

### Rubric part 1: is each item a confirmed discrepancy?

The rater transcribes the printed values from the packet and computes in Python. Item verdicts:

- **CONFIRMED** — the printed values cannot all be true under any rounding/truncation of the printed digits, and
  nothing printed in the paper (footnote, header, methods, legend) explains it. Family standards:
  - *k/N %*: no whole-number denominator between k and the printed group size reproduces the %, or k exceeds it, or
    a printed k/N does not give the printed %. A % that fits a smaller denominator (missing data) is **not** confirmed.
  - *GRIM/GRIMMER*: the scale is whole-number per participant (verified from the paper) and no n′ in
    [n − ⌊0.2n⌋, n] makes the mean (or mean and SD) possible.
  - *Sums*: printed parts do not add to the printed total, and no stated overlap, multi-response, missing or
    excluded category explains it.
  - *Test statistic / ratio–CI–p*: recomputed p (over rounding) is incompatible with the printed p beyond the C1
    rule or the C4 factor-2.5 rule; or an estimate lies outside its own CI; or CI and p from the *same* analysis
    disagree on significance at the stated α.
  - *Duplicate value (reviewer scan only)*: the same quantity (same group, time point, analysis) printed with two
    different values in two places beyond rounding.
- **NOT_CONFIRMED** with a reason: `CONSISTENT` (values fit; the checker misread or used the wrong group size),
  `METHOD_EXPLAINED` (a printed convention resolves it: different stated denominator, adjusted or exact/log-rank/
  stratified/one-sided p, stated missing data, overlapping categories, SE not SD, non-integer scale),
  `EXTRACTION_ARTIFACT` (cell or sentence was split/merged by the XML).
- **UNREADABLE** — the values cannot be located or read. Counts as not confirmed (floor).

**Bounded reviewer scan.** For every paper (flagged or not), each rater also scans the abstract and the table(s) and
sentences reporting the primary endpoint for discrepancies of the same families (including duplicate values), and
reports at most 3. A scan finding reported by only one rater is sent to adjudication.

### Rubric part 2: tier of each confirmed item, then of the paper

Definitions (trial papers):
- **Primary endpoint result:** the result for the endpoint the paper calls primary (or main/co-primary); if none is
  named, the first efficacy result in the abstract's results or the one its conclusion rests on.
- **Headline result:** any number printed in the abstract's results or conclusions.
- **Baseline/descriptive:** Table-1 characteristics, participant flow/CONSORT counts, follow-up time, dosing exposure,
  any number that does not enter an outcome result.
- **Cosmetic:** wrong as printed, but the paper makes the intended value unambiguous (e.g. a % off by ≤ 2 pp with k
  and N visible, swapped CI bounds, a dropped minus sign stated elsewhere, a label slip).

Tiers:
- **Tier 3 — primary endpoint / headline efficacy or safety conclusion affected**, non-cosmetic and
  **3a**: under at least one plausible resolution (which printed value is right), the direction, the significance
  status (CI vs null or p vs stated α), a stated ranking/comparison, or the qualitative conclusion of the primary
  result or of a headline result the conclusion relies on would change; or the prose states a direction/significance
  its own numbers contradict; **or 3b**: the item sits in the primary or a headline result and the conflicting
  printed values differ by ≥ 10% relative or ≥ 2 percentage points, with direction and significance unchanged.
- **Tier 2 — secondary outcome / subgroup / adverse-event result affected**: non-cosmetic, changes an outcome result
  (secondary endpoints, subgroup, sensitivity or per-protocol analyses, adverse-event/safety tables, response
  categories), or a primary/headline figure below the 3b thresholds with no change in direction or significance.
- **Tier 1 — cosmetic / Table-1 baseline descriptive slip**: cosmetic anywhere, or non-cosmetic but confined to
  baseline/descriptive numbers (a baseline variable that is the stated primary exposure/outcome is not baseline).
- **Tier U — unassessable**: the tier cannot be bounded to two adjacent tiers (e.g. which value is right decides
  Tier 1 vs Tier 3 and nothing in the paper says).

Decision rules: each confirmed item gets an interval [lo, hi] (U item = [1, 3]). Paper lo = max item lo, paper hi =
max item hi. lo = 3 → Tier 3; lo = hi → that tier; hi = lo + 1 → tier lo with `uncertain_up`; else Tier U. A paper with
no confirmed item is **NONE** (benign / method-explained / consistent). Tier 3 papers record `t3_basis` ∈ {3a, 3b,
3a+3b}. Prefer the paper's own statements (its stated primary endpoint, its own repetition of a value). Describe
displayed values only; never speculate about intent.

### Reconciliation and adjudication (fixed now)

- Each rater's paper outcome ∈ {NONE, T1, T2, T3, TU} is derived mechanically from its item ratings.
- If A and B give the same paper outcome, it is final (`uncertain_up` = OR, `t3_basis` = union).
- Otherwise — and for every paper with a scan finding reported by one rater only — the paper goes to **dual blind
  adjudication**: Adjudicator C (Claude Opus 5.5, fresh headless session) and Adjudicator D (Codex CLI), each
  independently seeing the dossier, packet and both ratings labelled "Rating X"/"Rating Y" in seeded random order.
  Each rules on every disputed item (confirmed or not; tier interval). An item is final-confirmed only if both C and D
  confirm it; its interval is the union of C's and D's intervals. The paper outcome is then derived by the rules
  above. Items confirmed by only one adjudicator are carried as sensitivity S_HIGH.

## Estimation (per cohort; `B = 10,000`, seed 20261218)

- Domain = checkable papers; strata F1, F2, F3, U with phase-1 sizes N_h; phase-2 outcomes y ∈ {0, 1}.
  Two-phase HT point: p̂ = Σ_h (N_h/N)·ȳ_h. Variance: stratified with finite-population correction (phase 1 is a
  census of the analysis set).
- Quantities: any confirmed (KPI), Tier 1, Tier 2, Tier 3, Tier 3a-containing, Tier 3b-only, Tier U, Tier 2-or-3;
  conditional tier mix among confirmed papers; benign/method-explained share among flagged papers (verified precision
  of the raw flag); estimated checker miss rate in U.
- Intervals: (i) Wilson and (ii) Clopper–Pearson on the Kish effective sample size n_eff = p̂(1 − p̂)/Var(p̂)
  (n_eff = Σn_h when p̂ ∈ {0, 1}); (iii) joint two-phase bootstrap: phase-1 multinomial redraw of stratum shares,
  phase-2 nonparametric resampling within strata, percentile 95% CI; (iv) secondary: the same bootstrap with phase-2
  stratum proportions drawn from their Jeffreys Beta(k + ½, n − k + ½) posterior (non-degenerate when k = 0).
  Exact Clopper–Pearson per stratum.
- Also reported over all analysis-set papers (non-checkable papers contribute 0 by definition).
- Sensitivity: (S1) `uncertain_up` promoted; (S2) Tier 3 restricted to 3a; (S3) Tier U → Tier 1 and → Tier 3;
  (S4) Rater A only and Rater B only; (S_HIGH) single-adjudicator confirmations counted; (S5) checker-listed items
  only (reviewer-scan findings excluded); (S6) duplicate-value findings excluded.
- Agreement A vs B: raw agreement and Cohen's κ on confirmed yes/no and on the 5-category paper outcome; linear
  weighted κ on ordered NONE < T1 < T2 < T3 among papers neither rater called U.
- **Every reported prevalence is labelled a floor, not a ceiling.**

## Privacy and conduct

- Paper-level identifiers (DOI, PMCID, PMID, title, authors, NCT/registry numbers) live only in `private/` and
  `data/` (git-ignored). `ONCOLOGY_ALZHEIMERS_PYRAMID.md` and `results/*.json` hold counts and rates only.
- `code/10_privacy_scan.py` scans every non-private output for DOI, PMCID, PMID, NCT/ISRCTN/registry patterns, URLs
  to articles, e-mails, and every title and identifier in the corpus (exact and 8-word-shingle title matches), and
  writes `results/privacy_scan.json`. It must report zero hits.
- Strictly local: no outreach, no posting, no git push, no Zenodo upload.

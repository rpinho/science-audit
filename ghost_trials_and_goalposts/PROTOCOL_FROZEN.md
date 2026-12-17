# PROTOCOL (FROZEN): Ghost Trials and Moving the Goalposts

Vanished patient data and post-start primary-outcome switching across ClinicalTrials.gov Phase 2 and 3 trials.

Frozen 2026-12-17, before any full study record, PubMed record or registry version history of an eligible trial was
downloaded. Anything changed after the freeze is a dated amendment in `AMENDMENTS.md` (reason and expected effect)
and is reported in the write-up. SHA-256 hashes of this file, the config and every prompt are in `FREEZE_MANIFEST.json`.

## 0. Stance

- Impartial and descriptive. No sponsor type, disease area or drug class is expected to do better or worse.
- An unpublished trial and an edited outcome are facts about public records. Neither is treated or described as
  misconduct; registries allow edits, and many edits are legitimate. No trial, paper, sponsor, investigator, journal
  or drug is named in any public output.
- Local research only: no outreach, posting, pushes or uploads.

## 1. Pre-freeze probes (disclosed)

Only these were run before freezing, to check feasibility and query syntax:
- API v2 count-only queries (`fields=NCTId`, small pages), `/version` and `/studies/metadata` (schema).
  Counts seen: 27,961 completed Phase 2/3 interventional trials with primary completion 2015-01-01 to 2023-12-31
  (all sponsor classes); 11,710 completed Phase 2/3 interventional trials with posted results and primary completion
  2018-01-01 to 2025-12-31.
- One PubMed `esearch` syntax test (two NCT numbers ORed; returned ids only) and one HTTP check of the FDA Orange
  Book download.
- **The official history endpoint.** `https://clinicaltrials.gov/api/int/studies/{nct}/history` (and `/history/{v}`,
  and the other `/api/int/` paths) returned HTTP 403 to plain scripted clients (curl, Python) on 2026-12-17. The
  website's own script gates these paths behind an access check (`/api/int/access-check`). `robots.txt` allows
  `/api/int/` but the server refuses non-browser clients. **We do not work around this gate** (no browser
  impersonation, header spoofing, access codes or CAPTCHA solving). The documented API v2 has no history endpoint and
  no field holding earlier versions. AACT snapshot archives require an account sign-in, which this study does not do.
- **Fallback source chosen.** The Internet Archive's public, documented Wayback Machine CDX and playback APIs hold
  captures of that same official endpoint's JSON (`/api/int/studies/{nct}/history/{v}`), served to the public by
  ClinicalTrials.gov and archived mostly on 2025-02-01 to 2025-02-03. A CDX listing (URL lists only, no content) for
  25 seeded trials from the Part B frame found captures for 24 of 25, with contiguous version numbers 0..N.
  One version JSON of an ineligible Phase 1 trial was opened to learn the format (`studyVersion`, full
  `protocolSection` as of that version, including `statusModule.lastUpdateSubmitDate`).

## 2. Part A: the ghost-trials census

### A1. Population (ClinicalTrials.gov API v2, one snapshot on the run date, `dataTimestamp` recorded)
`overallStatus = COMPLETED`, study type interventional, `phases` containing PHASE2 or PHASE3 (so Phase 1/2 and
Phase 2/3 records are included; Phase 1/2 is reported as a subset and excluded in a sensitivity analysis), primary
completion date 2015-01-01 to 2023-12-31. All sponsor classes are included in totals.

Follow-up: on the cutoff date 2026-12-17, every trial has at least 2 years 11.5 months since primary completion; trials
with primary completion on or before 2023-12-17 have at least 3 full years. A sensitivity analysis restricts to
primary completion 2015-2022 (at least 4 years).

### A2. Publication linkage (per trial)
1. **Registry results:** `hasResults == true`.
2. **Registry-linked publication:** any `referencesModule` reference of type RESULT or DERIVED with a PMID.
   (BACKGROUND references are not counted.)
3. **NCT-indexed PubMed record:** any PubMed record whose XML mentions the trial's NCT number (databank/secondary
   id, title, abstract or any other field). Found by batched all-fields `esearch` (100 NCT numbers ORed per query,
   POST, <= 3 requests/s, no API key) followed by `efetch` of every returned PMID and of every registry-linked PMID,
   then mapping each PMID to the NCT numbers its XML contains. **Positive control:** 150 seeded census trials are
   also searched one NCT number per query; the share of single-query PMIDs that the batched map recovers is reported
   (target >= 0.98; anything lower is disclosed and the missed trials are reclassified using the single queries).

**Primary ghost definition (G1, conservative):** no posted results AND no registry-linked RESULT/DERIVED publication
AND no PubMed record mentioning the NCT number (any date, any publication type). Protocols and design papers therefore
count as "published", which makes G1 a floor.

**Secondary definition (G2, results-plausible):** as G1, but a publication only counts if its PubMed date (earliest of
article date, issue date, PubMed entry date) is on or after the primary completion month and its publication types do
not include "Clinical Trial Protocol". G2 >= G1.

### A3. Validation of unlinked publications (referee-proofing)
- Draw a seeded random sample of 100 G1 ghost trials (order by SHA-256 of `20261217:ghostval:{NCT}`, take the first
  100).
- Automated search per trial, all results kept: (q0) Europe PMC full-text search for the NCT number; (q1) PubMed and
  Europe PMC search for the sponsor protocol id (`orgStudyIdInfo.id`, only if >= 5 characters and containing a digit);
  (q2) PubMed: main intervention name AND main condition (title/abstract), published from the start year on; (q3)
  PubMed: principal investigator surname [author] AND main intervention or main condition; (q4) Europe PMC: brief
  title keyword query (non-generic words) from the start year on. Up to 15 candidates per trial (ranked by number of
  queries returning them, then recency), with title, abstract, authors, journal and date.
- **Dual AI verification:** two independent verifiers (A = Claude, B = Codex CLI, high effort, clean-room processes
  with no personal context and no tools; Codex read-only) each read the registry summary and the candidate list and
  answer: does any candidate report results (any outcome, any format: article, letter, conference abstract, preprint)
  of this specific trial? Answer YES (with the candidate number) or NO. Agreement is final. Disagreements go to dual
  blind adjudication (both models again, each shown both answers in random order without model names). If the
  adjudicators disagree, the tie rule is **YES (published)**, the least-claim choice against the headline.
- **Estimates.** p = share of the 100 that were published without NCT linkage (Wilson and Clopper-Pearson 95% CIs).
  Validation-adjusted ghost trials = G1 count x (1 - p), CI from the Wilson bounds. Patient-weighted adjustment:
  q = enrolled patients in sample trials judged published / all enrolled patients in the sample (ratio estimator);
  adjusted vanished patients = G1 patients x (1 - q), percentile bootstrap 95% CI (B = 10,000, seed 20261217,
  resampling trials). Breakdowns apply the overall adjustment factor; this assumes the unlinked-publication rate is
  similar across groups, which is stated wherever adjusted breakdowns appear.

### A4. Breakdowns (trial counts and summed `enrollmentInfo.count`)
- **Disease area** (mutually exclusive, first match wins, in this order): Alzheimer's/Dementia (MeSH D003704 Dementia
  or D000544 Alzheimer Disease in the record's derived condition MeSH terms or their ancestors, or condition text
  containing "alzheimer"/"dementia"); Cancer/Oncology (D009369 Neoplasms, or cancer words); Cardiovascular (D002318
  Cardiovascular Diseases, or cardiovascular words); Mental Health (D001523 Mental Disorders, or psychiatric words);
  Other. Exact regexes are in `code/common.py` (frozen by hash).
- **Sponsor class:** Industry (`leadSponsor.class` INDUSTRY); Academic/NIH (NIH, FED, OTHER_GOV, NETWORK, OTHER);
  Other/unclassified (INDIV, AMBIG, UNKNOWN), reported separately.
- **FDA-regulated drug:** `oversightModule.isFdaRegulatedDrug` true / false / missing (missing is common for older or
  non-US records and is reported as its own level).
- **Generic-drug repurposing proxy:** trials in which every non-placebo intervention of type DRUG matches an active
  ingredient that has at least one approved ANDA (generic) product in the FDA Orange Book (download on the run date),
  matched on normalized ingredient names (salt and hydrate words removed) against intervention names, other names and
  intervention MeSH terms; at least one DRUG intervention required. Called "generic-drug trials" (a proxy for
  off-patent repurposing; the new-indication part is not verified).
- Enrollment: `enrollmentInfo.count` as registered; counts of type ESTIMATED on completed records are reported; a
  sensitivity analysis drops trials with enrollment > 10,000 (single trials can dominate patient totals).

## 3. Part B: moving the goalposts

### B1. Frame and cohort
Frame: completed, interventional, Phase 2/3 (as A1), posted results, primary completion 2018-01-01 to 2025-12-31,
lead sponsor Industry or Academic/NIH (as A4). Cohort: per stratum, order by SHA-256 of `20261217:partB:{NCT}` and
take the first 600 (N = 1,200). Phase-1 inclusion probability pi1 = 600 / frame size of the stratum.

### B2. Version history (source in section 1)
- Per trial: Wayback CDX listing of `clinicaltrials.gov/api/int/studies/{nct}/history*` (status 200 captures).
  Versions are numbered 0..N. "History available" = version 0 captured and the version numbers contiguous to the last
  captured one. Request pacing: >= 0.6 s per worker, 2 workers, exponential back-off on errors.
- The **final** state is the current API v2 record (official, run date). Versions submitted after the last archived
  version are not available; if the current primary outcomes differ from the last archived version's, the change is
  dated to the interval (last archived submit date, current `lastUpdateSubmitDate`].
- Version date = `statusModule.lastUpdateSubmitDate` of that version (version 0: `studyFirstSubmitDate`).
- **Baseline:** the last version whose date is on or before the trial's start date (`startDateStruct.date` of the
  current record; month-only dates are read as the last day of the month). If version 0 is dated after the start
  date, the trial is **retrospectively registered** and version 0 is the baseline; these trials are reported
  separately and included in a sensitivity analysis only.
- **Primary-outcome state** of a version = ordered list of primary outcomes, each normalized (lower case, Unicode
  NFKC, whitespace collapsed, punctuation other than digits/letters removed) on three fields: measure (title),
  time frame and description.
- **Change points** between the baseline and the last archived version are found by bisection: fetch both ends; if
  their states are equal, assume no change in between; otherwise split at the midpoint until adjacent versions are
  reached. A change that is later reverted inside an interval with equal ends is missed by this rule, so a seeded
  random 40 cohort trials with history are also fetched in full (every version) and the share of change points the
  bisection missed is reported.
- **Deterministic flags (per trial, prospective trials, net baseline -> final):** any primary-outcome change
  (measure, time frame or description); measure-or-timeframe change; change in the number of primary outcomes. Each
  change point is timed: **during enrollment/follow-up** (start < date <= primary completion date) or **after primary
  completion** (date > primary completion date). A trial is "changed after start" if its final state differs from
  its baseline; trials whose state changed and changed back are counted separately and not rated.

### B3. Blind dual classification
- **Phase-2 sample:** among prospective trials changed after start, 4 strata = sponsor (Industry, Academic/NIH) x
  timing (all change points during enrollment/follow-up, vs. at least one after primary completion); seeded order
  (SHA-256 of `20261217:rate:{NCT}`), 45 per stratum (all if fewer), target n = 180. pi2 = n_sampled / n_eligible in
  the stratum.
- **Packets (blinded):** the primary-outcome states in chronological order (State 0 = baseline, last = final),
  without dates, sponsor, NCT number, titles, investigator, site, journal, results or p-values. Drug names, product
  codes, registry ids, organisation names, URLs and emails are redacted (`[STUDY DRUG]`, `[CODE]`, `[ORG]`). Context
  given: phase, allocation, masking, number of arms, broad disease area, intervention types. Secondary outcome titles
  at baseline and at the final state are listed (to detect demotion/promotion). An automated blinding scan
  (NCT/registry-id regexes, sponsor names, intervention names) must find zero hits before any rating.
- **Raters:** Rater A = Claude, Rater B = Codex CLI, high effort, each packet in a fresh clean-room process with no
  personal context (Claude: no tools; Codex: read-only sandbox), cwd = an empty temporary folder.
- **Categories** (net change, State 0 -> final; plus a category for every transition):
  1. **Wording/formatting only** - same outcome(s), same time frame, same metric; rephrased, clarified, split or merged
     entries of the same measures.
  2. **Timeframe or metric shift** - same clinical concept, but the time point/window, scale, metric or analysis
     changed.
  3. **Substantive goalpost move** - a primary clinical outcome added, dropped, demoted to secondary, or replaced by a
     different concept.
  4. **Unassessable.**
  Highest applicable of 3 > 2 > 1. Raters also tag subtypes (added, dropped, demoted, promoted, replaced, timeframe,
  metric, wording).
- **Adjudication:** every net-category disagreement goes to dual blind adjudication (both models, each shown the
  rubric, the packet and the two ratings in seeded random order without model names). Adjudicators agree -> final;
  otherwise the least claim in the order 4, 1, 2, 3 (unassessable first, substantive last).
- **Post-primary-completion goalpost move:** a trial with final category 3 in which at least one transition rated 3
  by the deciding source (agreeing raters, or the adjudicator whose net category was kept) occurs at a change point
  after primary completion (deterministic timing). If the transition ratings are unavailable, any change point after
  primary completion with final category 3 is used, and the count is reported both ways.

### B4. Estimation and tests
- **Two-phase Horvitz-Thompson prevalence** of each category in the frame (prospective trials with history
  available), weight = 1 / (pi1 x pi2); category 3 is the primary Part B endpoint, overall and per sponsor stratum.
  95% CIs: two-phase stratified percentile bootstrap (B = 10,000, seed 20261217: resample cohort trials within
  sponsor strata, then rated trials within rating strata). Unweighted sample proportions get Wilson and
  Clopper-Pearson CIs.
- **Industry vs. Academic/NIH:** difference in HT prevalence of category 3 with bootstrap CI; difference in the
  deterministic changed-after-start rate (Newcombe CI, Fisher exact test).
- **Inter-rater agreement:** raw % agreement and Cohen's kappa (4 categories; bootstrap CI) on the net category.
- **Significance test:** share of trials reporting at least one primary-outcome analysis with p < 0.05 on
  ClinicalTrials.gov (p-value strings parsed: "<x" counts as significant when x <= 0.05; "<=0.05" counts as
  significant; trials with no primary p-value are excluded from the denominator and reported) among (i) rated trials
  with final category 3 vs. (ii) prospective cohort trials with no primary-outcome change after start. Fisher exact
  test (two-sided), Newcombe CI for the difference, and a Cochran-Mantel-Haenszel test stratified by sponsor. This
  is an association, not a causal estimate; trials that change outcomes differ in other ways.

## 4. Referee, privacy, outputs
- A separate blind Codex CLI referee pass (clean-room, read access to the lane including `private/`) audits
  arithmetic, the ghost validation, history-diff parsing, blinding integrity, and spot-checks substantive goalpost
  moves; its report goes to `referee/REFEREE_R1_CODEX.md` and our response with all required edits to
  `referee/RESPONSE_R1.md`.
- **Privacy:** NCT numbers, PMIDs, PMCIDs, DOIs, sponsor names, titles, investigator names and drug names stay in
  `private/` and `data/` (both git-ignored; the whole lane is git-ignored). Public outputs
  (`GHOST_TRIALS_AND_GOALPOSTS.md`, `results/*.json`, `figures/`, `referee/`) carry zero identifiers, checked by an
  automated scan with positive controls (`results/privacy_scan.json`, pass only if total hits = 0 and every control
  is detected).
- Figure: `figures/ghost_trials_and_goalposts.png`, plain English.
- Statistics: exact counts; Wilson and Clopper-Pearson for proportions; bootstrap B = 10,000; seed 20261217
  everywhere. Only the A3 adjusted estimate, the B4 category-3 prevalence and its sponsor difference are headline
  estimates; everything else is descriptive.

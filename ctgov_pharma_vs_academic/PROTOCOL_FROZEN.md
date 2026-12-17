# PROTOCOL (FROZEN): ClinicalTrials.gov statutory results vs. published papers, Industry/Pharma vs. Academic/NIH

Frozen 2026-12-17, before any trial results record or any article full text was downloaded. Before freezing,
only count-only queries (`countTotal`, `fields=NCTId`, page size 1), the API schema endpoint (`/studies/metadata`,
`/version`), one PubMed search-syntax test and one HTTP status check of the PMC Open Access bucket were run,
to confirm that the query syntax below works. Counts seen at that point: 5,716 Industry and 4,236
Academic/NIH completed Phase 2/3 interventional trials with posted results and primary completion between
2019-01-01 and 2026-12-17; 8,019 and 9,258 completed Phase 2/3 interventional trials with primary
completion between 2019-01-01 and 2024-12-17 (side metric, any results status).

Anything changed after the freeze is an amendment in `AMENDMENTS.md` (dated, with reason and expected effect)
and is reported in the write-up. The SHA-256 of this file and of every frozen input (prompts, config) is in
`FREEZE_MANIFEST.json`.

## 0. Stance

- Impartial and descriptive. Neither sponsor type is expected to do better. The question is how often the
  two public records of one trial (registry results and journal article) disagree, by sponsor type.
- A discrepancy is a difference between two documents. It is never treated or described as misconduct.
  No trial, paper, sponsor, journal, author or drug is named in any public output.
- No outreach, posting, pushes or uploads. Local research only.

## 1. Primary question and endpoint

Among Phase 2/3 trials completed 2019-2026 that posted structured results on ClinicalTrials.gov and have a
primary results article in the PMC Open Access subset, what share show a material or conclusion-changing
difference between the registry's primary-outcome results and the article, for Industry vs. Academic/NIH
lead sponsors?

- **Primary endpoint (P1):** proportion of audited pairs whose final category is 3 (material primary-outcome
  mismatch, conclusion holds) or 4 (conclusion-changing mismatch), denominator = all audited pairs in the
  stratum (n = 60 each, unassessable pairs included in the denominator). Because the comparison is limited
  to what a blinded reader can see in the registry record and the open-access article, P1 is framed as a
  **floor on detectable registry-vs-paper contradictions**, not as a true prevalence.
- **Single primary test:** Industry minus Academic/NIH difference in P1. Two-sided Fisher exact test; also a
  label-permutation test (10,000 permutations, seed 20261217). No other test is confirmatory.

## 2. Data sources

- ClinicalTrials.gov API v2 (`https://clinicaltrials.gov/api/v2/studies`), one snapshot taken on the run
  date; `dataTimestamp` from `/api/v2/version` recorded.
- NCBI E-utilities (PubMed esearch/efetch), and the public `pmc-oa-opendata` S3 bucket (JATS XML + per-
  article metadata JSON, latest available version, no sign-in). Rate limits: E-utilities <= 3 requests/s,
  S3 <= 16 concurrent requests. Article text is used only for local blinded rating; nothing from any article
  is redistributed.

## 3. Strata

- **Stratum A (Industry/Pharma):** `leadSponsor.class == INDUSTRY`.
- **Stratum B (Academic/NIH/Cooperative group):** `leadSponsor.class` in {NIH, OTHER, NETWORK, FED}.
- All other lead sponsor classes (OTHER_GOV, INDIV, UNKNOWN, AMBIG) are excluded from both strata.
- Collaborators are recorded. Pre-specified sensitivity S8: Stratum B restricted to trials with no INDUSTRY
  collaborator ("academic, no industry collaborator").

## 4. Main cohort (registry side)

Query: `filter.overallStatus=COMPLETED`, `aggFilters=results:with,studyType:int`,
`filter.advanced=AREA[LeadSponsorClass](<stratum classes>) AND AREA[Phase](PHASE2 OR PHASE3) AND
AREA[PrimaryCompletionDate]RANGE[2019-01-01,2026-12-17]`, all pages, full records.

Post-filters (applied in code to the downloaded records): `studyType == INTERVENTIONAL`; `phases` contains
PHASE2 or PHASE3 (PHASE1/PHASE2 and PHASE2/PHASE3 trials are included); lead sponsor class in the stratum;
`resultsSection.outcomeMeasuresModule` has >= 1 outcome with `type == PRIMARY`.

**Seeded order.** Every NCT ID gets the key `SHA-256("20261217:" + NCT ID)` (hex); trials are processed in
ascending key order within each stratum. This order is fixed before any linkage is seen.

## 5. Linking each trial to its primary results article (deterministic, no human choice)

Candidate PMIDs for a trial = PMIDs in the registry `referencesModule.references` with type RESULT or DERIVED
∪ PubMed esearch hits for `<NCT>[si] OR <NCT>[tiab]`. For each candidate, PubMed efetch XML gives title,
publication types, publication date, PMCID, DataBank accession numbers and abstract.

A candidate article is **eligible** if all hold:
1. It has a PMCID, its metadata JSON exists in the `pmc-oa-opendata` bucket, and its JATS XML downloads and
   has a `<body>`.
2. None of its PubMed publication types is in the excluded list (`config/study_config.json`
   `excluded_pubtypes`: reviews, meta-analyses, comments, editorials, letters, errata, retractions, case
   reports, guidelines, preprints, trial protocols, news, interviews, expressions of concern).
3. Its title does not match the frozen exclusion regex (`title_exclusion_regex`: protocol/design papers,
   post hoc/secondary/exploratory/subgroup/pooled analyses, long-term follow-up/extension, economic,
   qualitative, process evaluations, baseline-characteristics papers, corrections, reviews).
4. It refers to at most 2 distinct NCT IDs (union of PubMed DataBank NCT entries and NCT IDs in the title and
   abstract). Articles found only through a registry RESULT reference with no NCT ID anywhere are allowed.
5. The article is not retracted (bucket `is_retracted` flag false or absent).

Selection among a trial's eligible candidates, in order: (a) listed in the registry as a RESULT reference;
(b) has at least one preferred publication type (`preferred_pubtypes`: randomized controlled trial or
clinical trial types); (c) earliest PubMed publication date; (d) lowest PMID.

One article per trial and one trial per article: if an article is selected for two trials, the trial that
comes first in the seeded order keeps it and the other trial is recorded as "article shared" and not matched.

A trial with an eligible selected article is a **matched pair**. Matched pairs are capped at the first **400
per stratum** in seeded order (if fewer exist, all are kept). Linkage yield (matched / trials with results)
is reported per stratum.

Pre-AI automated screens cannot always tell a primary results article from a secondary one. Raters grade such
pairs as category 5 (unassessable); they stay in the P1 denominator.

## 6. Audit sample

The first **60 matched pairs per stratum** in seeded order (120 total). Each gets a random packet ID
`P` + 3 digits, assigned by sorting the 120 pairs by `SHA-256("20261217:packet:" + NCT ID)`; the key from
packet ID to trial, article and stratum is stored only in `private/`.

## 7. Blinded packets

Each packet has two parts.

**Section R (registry):** for each registry PRIMARY outcome measure (up to 6 shown; the total count is
stated): title, description, time frame, population description, parameter and dispersion type, unit, group
titles and descriptions, analyzed N per group, all measurement values with spread/limits, and all statistical
analyses (compared groups, method, parameter, estimate, CI, p-value, non-inferiority type). Also: number of
registry primary outcomes, participant flow (STARTED and COMPLETED per group), serious adverse events
(affected/at risk) and all-cause deaths per group if posted. Registry primary outcome definitions from the
protocol section are listed too. Not shown: titles, sponsor and collaborator fields, identifiers, locations,
officials, dates, references, conditions keywords beyond the outcome text.

**Section P (paper):** from the JATS XML: abstract (sub-sections titled funding, trial registration,
registration, or clinical trial number removed); body sections except those whose titles match
introduction/background, discussion (a "conclusion(s)" section is kept), funding, acknowledgement(s),
conflict/competing/disclosure(s), author contribution(s), data availability/sharing, ethics/ethical
approval/consent to participate/publish, abbreviations, supplementary material, references; all tables (as
plain text, with captions and footnotes) and figure captions. Not shown: article title, journal, authors,
affiliations, dates, DOIs, references, funding statements. If the paper text exceeds 90,000 characters, the
methods section is truncated first (results and tables kept); truncation is stated in the packet.

**Redaction, both sections, same placeholders on both sides:**
- intervention names and their `otherNames` from the registry (case-insensitive, whole word, longest first,
  except names on the control stoplist such as placebo, saline, sham, usual care) -> `[INTERVENTION k]`;
- trial acronym, organization study ID and secondary IDs -> `[ID]`;
- lead sponsor, collaborator and responsible-party organization names, the journal title, and author
  surnames (case-sensitive, >= 4 letters) and full author names -> `[ORG]` / `[NAME]`;
- regex classes: NCT/ISRCTN/EudraCT/ChiCTR/ACTRN/CTRI/DRKS/jRCT/UMIN/IRCT/PACTR registration numbers, DOIs,
  PMIDs/PMCIDs, URLs and emails -> `[ID]`; company-style drug codes (2-5 capital letters, optional hyphen,
  3-7 digits, e.g. "ABC-1234") -> `[CODE]`; organization phrases (Inc, Ltd, LLC, GmbH, AG, plc, Corp,
  Pharmaceutical(s), Pharma, Biosciences, Therapeutics, Biotech; University, Hospital, Institute, College,
  Medical Center/Centre, Foundation, National Institute(s), Council) -> `[ORG]`.

**Blinding integrity check (automated, before rating):** every packet is scanned for the unredacted
identifiers of its own pair (NCT IDs, PMCID, PMID, DOI, sponsor and collaborator names, journal title, author
surnames, trial acronym, org study ID). Any hit is redacted and the scan repeated until zero; the number of
residual hits fixed this way is reported. Residual leakage that no rule can catch (for example trial size,
multinational design, an unredacted brand name) is disclosed and measured by the sponsor-guess check (S7).

## 8. Raters and adjudication

- **Rater A = Claude** (`claude -p --model opus`), **Rater B = Codex CLI** (`codex exec`, its configured
  default model, read-only sandbox). Both run inside `clean-room` (no personal context), one fresh process per
  packet, working directory = an empty temporary folder holding nothing but the prompt. Claude runs with all
  tools disallowed. Codex transcripts (stderr) are checked afterwards for any shell command; a packet whose
  Codex run executed any command that reads files is re-run once with the same prompt, and the count is
  reported.
- The prompt is `prompts/rater_prompt.md` followed by the packet. Output: one JSON line per packet (schema in
  the prompt). A run that does not return valid JSON is retried up to 2 times; still invalid -> recorded as
  a failed rating and adjudicated.
- **Agreement** = same category (1-5). **Dual blind adjudication of every disagreement:** two fresh
  adjudicators (Claude opus and Codex, same clean-room set-up) each receive `prompts/adjudicator_prompt.md`, the
  rater prompt (rubric), the two ratings labelled Rating 1/Rating 2 in an order fixed by
  `SHA-256("20261217:adj:" + packet ID)` (first hex digit even -> Rater A shown first), and the packet. They
  are not told which model produced which rating.
- **Final category:** if the raters agree, that category. Otherwise, if both adjudicators agree, their
  category. Otherwise the **less severe** of the two adjudicated categories, with the order
  5 (unassessable) < 1 < 2 < 3 < 4 (the claim that asserts the least). Sensitivity S5 uses the more severe one.
- After everything is final, the sponsor key is joined. Nothing about strata is looked at before the final
  categories file is written and hashed (`private/final_categories.jsonl`, hash appended to
  `FREEZE_MANIFEST.json` as an amendment-free run record).

## 9. Statistics (all pre-specified)

For each stratum and each proportion: exact count, Wilson 95% CI, Clopper-Pearson 95% CI, percentile
bootstrap 95% CI (B = 10,000, seed 20261217).

- P1 (primary): categories 3 or 4, all-pairs denominator. Difference (A minus B) with stratified bootstrap
  95% CI (resampling within each stratum, B = 10,000) and Newcombe hybrid-score CI; two-sided Fisher exact
  p and permutation p (10,000 label shuffles).
- S1: category 4 alone (same statistics).
- S2: P1 with the assessable denominator (category 5 excluded).
- S3: the full 5-category distribution per stratum; permutation test of the chi-square statistic (10,000).
- S4: inter-rater agreement: raw % agreement and Cohen's kappa (5 categories, unweighted) with bootstrap
  95% CI; kappa for the binary P1 indicator; agreement between the two adjudicators.
- S5: tie-break sensitivity (more severe adjudicated category).
- S6: P1 by each rater alone (Rater A only, Rater B only).
- S7: blinding check: per rater, share of "cannot_tell" sponsor guesses and, among the rest, share correct
  with exact binomial test against 50%.
- S8: Stratum B without any INDUSTRY collaborator.
- S9: descriptives: linkage yield, phase mix, randomized share, median enrollment, median months from primary
  completion to article publication, likely-explanation tallies for categories 3-4.

No multiplicity correction: P1 is the only confirmatory test; everything else is descriptive or sensitivity.
Power note, stated in advance: with 60 vs 60, only large differences (about 20 percentage points or more at
P1 rates near 20-30%) are detectable with ~80% power. A non-significant difference is not evidence that the
strata are equal; the CI of the difference is the main result.

## 10. Side metric: registry results-reporting by sponsor type (pure registry, no articles)

Cohort: census of all trials returned by `filter.overallStatus=COMPLETED`, `aggFilters=studyType:int`,
`AREA[LeadSponsorClass](<classes>) AND AREA[Phase](PHASE2 OR PHASE3) AND
AREA[PrimaryCompletionDate]RANGE[2019-01-01,2024-12-17]` (>= 2 years before the 2026-12-17 data cutoff),
with the same post-filters as section 4 except the results requirement, and primary completion date type
ACTUAL. Expected N is ~17,000 (>= 1,000 required).

- Partial dates `YYYY-MM` are set to the last day of the month (shortest apparent delay).
- **R1:** first results submission (`resultsFirstSubmitDate`) within 365 days of primary completion.
- **R2:** results submitted by the data cutoff (ever).
- **T:** days from primary completion to first results submission; Kaplan-Meier with censoring at the
  cutoff; median with 95% CI (log-log transformed); log-rank test Industry vs Academic/NIH.
- Delay certification: share with `dispFirstSubmitDate` present (a certification/extension request);
  sensitivity excluding them.
- Subset sensitivity: `oversightModule.isFdaRegulatedDrug == true` (a proxy for trials subject to the US
  results-reporting requirement; this study does not decide legal applicability and does not call any trial
  non-compliant).
- **Peptide flag:** any intervention of type DRUG, BIOLOGICAL, COMBINATION_PRODUCT or DIETARY_SUPPLEMENT whose
  name or other names (lower-cased) contain a term in `peptide_terms` (whole word) or a word matching
  `\b[a-z]+tides?\b` other than the nucleotide words in `peptide_suffix_exclude`.
- **Off-patent generic-only flag (repurposing proxy):** the trial has >= 1 DRUG intervention that is not a
  control, every non-control DRUG intervention matches >= 1 term in `off_patent_generic_terms` (whole word,
  case-insensitive, name or other names), and the trial has no non-control intervention of type BIOLOGICAL,
  GENETIC, DEVICE, RADIATION, PROCEDURE or COMBINATION_PRODUCT. A control is an intervention whose lower-cased
  name contains "placebo", "sham" or "vehicle", or equals a `control_stoplist` entry. This proxy marks trials
  that test only long-generic drugs; it does not establish that the indication is new.
- Reported per stratum and per stratum x flag: n, R1 and R2 with Wilson CIs, KM median T; Industry minus
  Academic differences with Newcombe CIs and Fisher/chi-square p; share of flagged trials led by each
  stratum. Exploratory logistic regression of R1 on stratum, flag and stratum x flag.

## 11. Privacy

- All identifiers (NCT, PMCID, PMID, DOI, sponsor names, drug names, titles, authors, journals) stay in
  `private/` and `data/` (both git-ignored).
- Public outputs (`CTGOV_VS_PAPER_REPORT.md`, `results/summary.json`, `figures/ctgov_pharma_vs_academic.png`,
  `referee/`) contain zero identifiers. Packets are referred to only by packet ID.
- An automated scan (`code/privacy_scan.py`) checks every public output (PNG checked through its embedded
  text metadata and its source data) against: identifier regexes (NCT, PMC, DOI, PMID context), the exact
  PMIDs, PMCIDs, DOIs, NCT IDs, sponsor/collaborator names, journal titles, author names and audited-sample
  intervention names from `private/`, and 6-word title shingles. A positive control file seeded with one
  instance of each identifier type must be fully detected. Output: `results/privacy_scan.json` with
  `total_hits: 0` and `pass: true` required.

## 12. Referee

After the report and JSONs are written: a separate Codex CLI referee pass in clean-room. Part 1 (blind): the
referee gets only the blinded packets and final ratings of every category 3/4 pair (no sponsor key) and
re-grades them. Part 2: read-only access to the lane to recompute every number in `results/summary.json`
from `private/`, check blinding integrity and privacy. Report: `referee/REFEREE_R1_CODEX.md`; response and
any edits: `referee/RESPONSE_R1.md`. Referee re-grades are reported next to the final categories; they do not
overwrite them unless the referee shows a clear error in reading a number (an amendment, reported).

## 13. Frozen inputs

- `prompts/rater_prompt.md`, `prompts/adjudicator_prompt.md`
- `config/study_config.json` (seed, cutoff, keyword lists, regexes, caps)
- this file

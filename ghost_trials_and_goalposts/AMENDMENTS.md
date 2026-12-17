# Amendments to the frozen protocol

Each amendment is dated, gives the reason and the expected effect, and says what had been seen when it was made.

## A1 (2026-12-17, before any classification): text normalization undoes HTML and markdown escaping
- **Change:** before normalizing outcome text (protocol B2), HTML tags are stripped (only real tags: `<` followed by a
  letter, so `<50` is kept), HTML entities are decoded (twice, for double escaping) and markdown backslash escapes are
  removed. The same un-escaping is applied to the text shown to raters.
- **Reason:** in a 3-trial smoke test, the archived `/api/int` JSON wrote `/` as `&#x2F;`, `<` as `&lt;` and lists as
  `<ul><li>`, while API v2 writes `\<` and markdown lists. Without this, every trial looked "changed" between its last
  archived version and the current record. These are encoding differences, not edits.
- **Effect:** removes false change points. Permanent tests: `tests/test_history_norm.py`. A negative control is added
  to the analysis: trials whose current record has the same last-update date as the last archived version must show
  no difference between the two.
- **Seen at the time:** 6 smoke-test trials' version states; no ratings, no p-values, no cohort-level counts.

## A2 (2026-12-17, before any breakdown by ghost status): generic-drug matching splits combined intervention names
- **Change:** an intervention name that lists several products ("X and Y", "X, Y, Z", "X + Y") counts as generic only
  if every listed component (placebo-like parts dropped) contains a generic ingredient. Also fixed a column-index bug
  (the Orange Book application type is column 6 of 14, index 5) that had made every trial non-generic.
- **Reason:** the frozen rule says every non-placebo DRUG intervention must be a generic ingredient. A spot check of 8
  flagged trials showed combined names where one generic word ("... and a generic ingredient") made an experimental antibody
  count as generic. Splitting matches the frozen intent.
- **Effect:** generic-drug trials 7,856 -> 7,443 of 27,961. Permanent tests: `tests/test_generic.py`.
- **Seen at the time:** overall census totals (27,961 trials; G1 = 6,760) and the generic-flag distribution; no
  breakdown of ghost status by generic flag.

## A3 (2026-12-17, operational only): archive request pacing
- **Change:** 6 workers sharing a global minimum gap of 0.5 s between requests (at most 2 requests/s), instead of 2
  workers at 0.6 s each; back-off starts at 8 s. Trials are processed in the frozen per-stratum cohort order (B1 key
  `20261217:partB:{NCT}`), interleaved by rank (Industry 1, Academic 1, Industry 2, ...), so any prefix of the run is
  exactly the first k trials of each stratum's frozen order, itself a seeded random subsample.
- **Reason:** each archive playback request takes about 5 s, so 2 workers would need about 8 hours.
- **Effect:** none on results (same captures, same rules).

## A4 (2026-12-17, before any rating): Codex CLI unavailable; interim Rater B
- **Event:** the first Codex CLI call (smoke test on one validation packet) failed with "You've hit your usage limit
  ... try again at Dec 21st, 2026 6:49 PM" (account-wide; also outside the clean-room wrapper). Buying credits is the
  owner's decision and was not done. The Gemini CLI tier is retired; the Antigravity CLI's Gemini quota had 5% of the
  week left (one test call used about 1 point); the only local model is a small Qwen3. None can carry about 300 rater
  calls today.
- **Change:** Rater A stays Claude (as frozen). The frozen Rater B (Codex CLI, high effort) is **deferred**, not
  dropped: `code/run_codex_stage.sh` reruns Rater B, dual adjudication, finalization, the analyses and the Codex
  referee after the reset, and the write-up is regenerated from it. Until then, an **interim Rater B = Claude Sonnet
  (high effort)** runs in separate clean-room processes, blind to Rater A, with the same prompts and packets; dual
  adjudication uses Claude Opus + Claude Sonnet. An interim referee pass is run by a fresh clean-room Claude Opus
  process; the Codex referee pass stays required.
- **Effect:** every number that depends on Rater B, adjudication or the referee is labelled **provisional (interim
  Rater B)** in the write-up. Same-vendor raters are less independent, so agreement and kappa are expected to be
  higher than with Codex; the categories themselves may shift when Codex re-rates.
- **Seen at the time:** one Claude answer and one Gemini answer for validation packet 1 (both "published"); used only
  to test the runners, then discarded (the run starts from empty rating folders).

## A5 (2026-12-17, operational, before any cohort-level result): fewer archive requests per trial
- **Change:** (1) Retrospective status is decided from the current record's `studyFirstSubmitDate` (identical to
  version 0's date), so it needs no fetch. Retrospectively registered trials are only used in a sensitivity analysis,
  so for them only version 0 is fetched and compared with the current record (net change); their change points are
  not located. (2) For prospective trials, the baseline version is found by galloping up from version 0 (1, 2, 4, ...)
  and then bisecting, instead of bisecting the whole version range. Same baseline by construction (version dates are
  monotone).
- **Reason:** archive playback requests take 6-12 s and about a quarter return HTTP 503; the first schedule implied
  more than 12 hours.
- **Effect:** none on the prospective analyses; retrospective trials get no change-point timing.

## A6 (2026-12-17, before the rating sample was drawn): edits of unresolved timing
- **Event:** in the first 57 processed cohort trials, about 15% of changed prospective trials had their only
  post-start edit after the archive's last capture, with the last captured version dated before primary completion,
  so the edit's timing relative to primary completion cannot be resolved (protocol B2 dates it to an interval). The
  frozen protocol defines two rating strata (all edits during the trial / at least one after primary completion) and
  does not say where such trials go.
- **Change:** for sampling, trials of unresolved timing join the "at least one after primary completion" rating
  stratum of their sponsor (pi2 computed over the merged stratum, so the two-phase estimator stays unbiased). For the
  timing-specific estimate (substantive move after primary completion), the **strict** version counts only edits
  confirmed after primary completion; the **lenient** version also counts unresolved ones. The deterministic tables
  report "timing unclear" as its own column.
- **Seen at the time:** deterministic flags for those 57 trials (net change in 39 of 41 prospective trials, all with
  results-era edits); no rating, no p-value, no sample.

## A7 (2026-12-17, before the rating sample was drawn): redaction fixes found by a packet dry run
- **Event:** a dry run of the packet builder on the first processed trials (scratch folder, discarded; no rating)
  had 3 blinding-scan hits and one leak the scan did not catch: (a) intervention names such as "X then placebo" were
  skipped whole as controls, so "X" stayed visible; (b) an organisation listed as the overall official ("<company>
  Clinical Trial") was treated as a person, and its last word flagged; (c) a sibling study's sponsor protocol number of
  the form letter-digits-hyphen-digits was not caught by the code pattern.
- **Change:** combined intervention names are split into components (same splitter as amendment A2) and each
  non-control component is redacted; officials whose name looks like an organisation, contains "&", or ends in an
  ordinary English word are treated as organisations; codes matching `[A-Z]{1,4}\d{1,4}-\d{3,6}` become `[CODE]`
  (scale names such as SF-36, PHQ-9 and COVID-19 are untouched); trial acronyms that are ordinary English words are not
  treated as identifiers. Drug placeholders read `[INTERVENTION k]` (numbered per trial, consistent across states)
  rather than the protocol's `[STUDY DRUG]`, because interventions include devices, procedures and behaviours.
  Permanent tests: `tests/test_packets.py`.
- **Effect:** blinding-scan hits 0 on the dry run. No change to which trials are sampled.

## A8 (2026-12-17, after the frozen validation result; referee-prompted sensitivity): expanded candidate lists
- **Event:** an early interim referee pass on Part A (fresh clean-room Claude, private notes) found that the frozen
  candidate ranking (number of queries, then recency, top 15) hid many specific hits: 85 of 100 packets had more than
  15 hits; 127 hits from the registry-number full-text search and 1,810 hits from the protocol-number, drug+disease and
  investigator searches were cut, while loose title-word hits filled the slots. 8 of the 23 matches sat at ranks 7-15.
  So the frozen estimate (23/100 published) is probably an **underestimate**, and the adjusted ghost totals probably
  **overstated**.
- **Change (sensitivity only; the frozen result stays primary):** the searches are re-run saving every hit
  (`candidates_full.jsonl`). Each packet judged NO is re-verified, blind and with the same prompt, using an expanded
  list: every hit from the specific searches first (ranked registry-number full text > protocol number > investigator >
  drug+disease, then by number of searches), then title-word hits, up to 40, each labelled with how it was found.
  Packets judged YES stay YES. Same dual-checker, dual-adjudication and tie rules.
- **Wording fix:** 12 of the 23 matched papers were found by the registry-number full-text search, so they do cite the
  number in their full text; only their PubMed record lacks it. The write-up now says "not linked by registry number on
  the registry or in PubMed" instead of "without citing the registry number".

## A9 (2026-12-17, after the generic-drug breakdown had been computed; referee-required fix): generic-drug flag
- **Event:** the interim referee found that for trials with a single kept DRUG intervention, the MeSH fallback
  accepted the trial if any one intervention MeSH term (often the comparator's) was generic, contradicting the frozen
  "every non-placebo DRUG intervention" rule (287 trials exposed; 9 of 12 sampled were misclassified), and that
  interventions such as "X + placebo" were skipped whole as placebo.
- **Change:** the MeSH fallback now needs every intervention MeSH term to be generic; an intervention counts as
  placebo-like only if every component of its name is placebo-like. Tests added to `tests/test_generic.py`.
- **Effect:** generic-drug trials 7,443 -> 7,153. The generic breakdown is descriptive and had shown no material
  difference before the fix; the referee's bound on the change was about 0.3 percentage points.

## A10 (2026-12-17, during the history fetch, before any packet was built or graded): top-up of the grading sample
- **Event:** a dry run of the sampling step on the first ~200 fetched trials showed that almost every post-start
  change falls after primary completion (usually around results posting). The "during enrollment" cells would hold
  only a few dozen trials in the full cohort, so the frozen rule (45 per sponsor x timing cell, all if fewer) would give
  about 130 graded trials, below the target of 180 and the requested 150-200. No packet had been built or graded, and
  the dry-run output was discarded.
- **Change:** cells first get min(45, eligible) as frozen. If the total is under 180, the shortfall is spread one trial
  at a time, round robin in sorted cell order, over cells that still have unsampled trials, taking the next trials in
  the frozen seeded order. pi2 stays n_sampled / n_eligible per cell, so the Horvitz-Thompson weights remain exact.
- **Effect:** more precise estimates in the "after primary completion" cells; the "during" cells are graded in full.

## A11 (2026-12-17, before Part B sampling and grading): ordered-list formatting across archive and API versions

- The parsing negative control flagged same-date description differences. The differences consisted of list numbers added by the current API's markdown rendering where the archive rendered the same entries as HTML bullets.
- Strip leading ordered-list markers during normalization, treating them like existing bullet markers. Numbers in the body of an item remain part of the comparison. Recompute the cohort rows from the cached versions.
- The full-version check reads all numbered versions for all 40 sampled histories. Its bisection miss rate uses the histories where bisection was performed. Retrospective trials still contribute to baseline and net-change verification.

## A12 (2026-12-17, before Part B grading): packet safeguards and timing implementation

- Use identifiers present in both the current record and the archived versions that supply packet states. Screen for explicit calendar dates and p-values and provide all baseline and final secondary-outcome titles. Require a passing scan bound to the exact packet text before any grading.
- Apply the post-completion rule to category-3 transitions identified by either deciding answer when two answers agree on the net category. The confirmed-timing analysis uses changes known to occur after primary completion. The broader sensitivity includes unknown timing. Use change-point timing as the fallback only when no deciding answer has a valid transition grade. Report transition-only and change-point-only results for comparison.

## A13 (2026-12-17, after grading began, before adjudication): supplemental cross-corpus blinding check

- The protocol scan found zero hits before grading. A supplemental search against names from other records found references to external organizations and citations that were outside that first scan. We stopped grading and expanded the packet redactions. We distinguished direct references from ordinary medical phrases that coincided with names in other records.
- Rebuild and rescan the exact packets. Use fresh ratings for any packet whose text changed. Retain ratings only when their full prompt is identical, verified by SHA-256.
- The sample and grading rubric stay fixed. Redaction preserves outcome concepts, for example by giving a performance scale a neutral label.

- The supplemental checks used names and identifiers already present in the local study files, the saved FDA ingredient and brand-name list, and citation patterns. The exception map is stored with the private packets so the revised packets can be reproduced locally.

## A14 (2026-12-17, after the significance comparison): sparse-data reporting

- The prespecified significance comparison had eight trials with a primary p-value and one significant trial. We retain the Fisher and continuity-corrected Mantel–Haenszel tests. Sponsor groups with only one outcome status contribute no information to the latter test. We report how many strata contributed.
- With zero significant trials in the unchanged group, the pooled odds ratio has no finite estimate or standard confidence interval. The JSON records these as null. This reporting correction leaves both p-values unchanged.

## A15 (2026-12-17, after independent review): rerate the Part B sample after stronger redaction

- The independent review found observed results and identifying references in packets that had passed the automated scan. Keep the earlier grades and aggregates privately for comparison and exclude those grades from the revised estimates.
- Extend the dictionary check across the full local registry and ingredient files. Remove descriptions from the five packets with documented results or trial-conduct disclosures, leaving outcome titles and time frames available for grading. Screen other packets for observed-result sentences, dates, cross-trial references and product codes. Replace names of organizations in clinical criteria with neutral labels.
- Clarify that the frozen baseline includes registrations on the trial's start date. Keep the frozen prompts on disk and append this clarification at runtime. Grade and adjudicate all 180 revised packets from scratch. Use the original bootstrap seed for every Part B estimator so identical estimators use identical draws.

## A16 (2026-12-17, after independent review): reconcile census linkage and repeat validation

- Two cached PubMed records contradicted the census publication map. Re-fetch those XML records, check that they contain the corresponding registry numbers and update the map. Review the available validation candidate records for further contradictions.
- Recompute the seeded validation sample from the corrected census. Preserve the two raters and frozen tie rule, reuse only exactly matching Opus prompts and complete the Codex verification. Rebuild the expanded verification after finalizing the original judgments.
- The stricter publication definition requires a fetched record with a usable date and publication type. Correct the four-year follow-up restriction and describe the comparator drug and enrollment groups as defined in the registry.

## A17 (2026-12-17, after independent review): expand specific validation searches

- The original searches were capped at 20 retrieved hits per query, and recency ranking used publication year. Abstracts were limited to 2,500 characters in the original packets and 1,500 in the expanded packets. Preserve that original evidence for the primary validation.
- For the expanded sensitivity, rerun specific queries that hit the original cap with pagination, up to 200 per query. Retain the original title-word results and the expanded 40-candidate review limit. Within query-priority and query-count ties, rank by the most precise available publication date.

## A18 (2026-12-17, after the first follow-up blinding audit): targeted packet review

- The first follow-up found residual identifying references and observed findings in 46 packets. We also addressed the adjacent ambiguous cases. Exact private edits removed 118 passages across 49 packets. Ratings from those inputs were replaced. Unchanged revised inputs were matched by prompt hash before reuse.
- An independent verification checked all 180 packet hashes, confirmed that none of the 118 passages remained, and found no remaining direct disclosures in its targeted spot-check.

# AMENDMENTS

Changes made after the freeze (2026-12-17 15:58 UTC), dated, with reason and expected effect. None changes the
cohort, linkage, sampling, rubric, categories, adjudication rule or statistics.

## A1 (2026-12-17, after packets were first built, before any rater saw any packet): redaction hardening

**Reason.** A manual leak check of the first packet build (by the unblinded builder, looking only for
identifying text, not at results) found identifying text the frozen rules missed, and one rendering bug:

1. The company-drug-code rule (`[A-Z]{2,5}-?\d{3,7}` -> `[CODE]`) also matched the registry's own arm/group
   IDs (`OG000`, `FG000`, `EG000`, `BG000`), which raters need to map arms. Group IDs are now exempt.
2. Author competing-interest statements under section titles the anchored title rule missed (e.g. "Author
   disclosures"), "drug donated by <company>" sentences in methods, and data-sharing sentences naming a company.
   Now: section titles containing funding/acknowledgement/competing/disclosure/contribution/data-sharing/ethics
   words are dropped wherever the word sits in the title; sentences stating funding, sponsorship, donations,
   competing interests, writing support or data-sharing routes are removed and replaced by a fixed marker
   ("[sentence(s) on funding/competing interests/data sharing removed]").
3. Names of large pharma/biotech/diagnostics companies used as reagent or vaccine vendors ("assay (Company)")
   were not covered. A fixed list of ~120 company names (`COMPANIES` in `code/redact.py`) is now -> `[ORG]`.
4. Site lists with investigator names ("PI: Dr First Last"): titled names (Dr/Prof/Mr/Ms/Mrs + name) -> `[NAME]`.
5. Organisation words extended with Clinic(s), Network, Consortium, Alliance, Cooperative Group, Health
   Service, (NHS) Trust. Scale and criteria names that contain organisation words and identify no sponsor are
   protected (e.g. Hospital Anxiety and Depression Scale, the ECOG performance scale,
   New York Heart Association class, American College of Rheumatology criteria).
6. An acronym in parentheses right after a redacted organisation ("[ORG] (ABCD)") is redacted everywhere in
   that packet; all-caps trial nicknames next to "trial/study/program" ("ABCDE-1 trial", "trial (ABCDE-1)") are
   redacted everywhere in that packet as `[ID]`.
7. Extra control terms for intervention redaction (standard of care, current care, usual/supportive care,
   standard treatment/therapy, best available therapy, observation), so control arms keep readable names.
   (The side-metric control definition is unchanged.)
8. Bug: abstracts that mix plain paragraphs and titled sub-sections lost their paragraphs; fixed.

**Expected effect.** Better sponsor blinding; no effect on which pairs are audited or on the rubric. Residual
leakage remains possible (trial size, design, unredacted brand or trial names) and is measured by the
pre-specified sponsor-guess check (S7). The code at this point and the final packets were hashed into
`FREEZE_MANIFEST.json` (`run_records`) before rating started.

## A2 (2026-12-17, during the first minutes of rating, before any agreement, category tally or sponsor join was looked at): rater effort pinned

**Reason.** Inside `clean-room` neither CLI loads the user's configuration, so Codex ran with reasoning
effort "none" (its transcript header said so) and Claude ran at its unstated default. The protocol named the
models but not the effort. For a careful numeric comparison both raters, and both adjudicators, are now pinned
to high effort: `claude -p --model opus --effort high` and `codex exec -c model_reasoning_effort=high`.
**Action.** The partial runs (Claude: 47 packets; Codex: 30 packets) were stopped, moved unread to
`private/abandoned/` and not used. Only one abandoned Claude output (packet P001) was opened, as a format
check of the JSON; abandoned Codex transcripts were opened only to read the run header and token counts. Both raters were restarted from packet P001 on the unchanged, hashed packets.
**Expected effect.** None on the design; possibly better reading accuracy.

## A3 (2026-12-17, after the sponsor join): post hoc exploratory analyses added (labelled as such everywhere)

**Reason.** Two things seen after the join needed checking before any interpretation: (1) the pre-specified
blinding check (S7) failed: every named sponsor guess was correct for both raters; (2) the audited strata differ
strongly in design (Academic/NIH: mostly phase 2, smaller, half randomized; Industry: mostly phase 3).
**Added (`code/exploratory.py`, `results/summary.json` -> `exploratory_post_hoc`):** E1 logistic regression of
P1 on sponsor type adjusted for phase 3, randomization and log enrollment, and a Mantel-Haenszel odds ratio
stratified by phase 3 (all pairs and assessable pairs); E2 frequency of packet cues that could reveal sponsor
type; E3 reason for unassessable grades; E4 components of category-3 grades.
**Status.** Exploratory only. The pre-specified primary result is reported unchanged and first; these analyses
inform its interpretation and are never used to replace it.

## A4 (2026-12-17, after referee R1): implementation notes, corrections and added sensitivities

No frozen category, cohort, rubric or primary test changed. Recorded here because the referee asked for them:

1. **Cohort download.** Protocol section 4 says "full records". The cohort was downloaded with selected fields
   (identification, status, sponsor, oversight, design, interventions, references, primary outcome definitions,
   outcome types), and full records were fetched for the 120 audited trials. The referee found no resulting cohort
   difference.
2. **Power note corrected.** The frozen note (about 80% power for a 20-point difference) was optimistic. Exact
   two-sided Fisher power at 60 per group: 73% (10% vs 30%), 65% (15% vs 35%), 60% (20% vs 40%), 54% (30% vs 50%).
   The frozen text is kept in `results/summary.json` next to the correction.
3. **Side-metric date conventions made explicit.** A first submission dated before primary completion counts as
   within 365 days for R1 and as day 0 for Kaplan-Meier (77 trials). Added: a 0-365-day-only sensitivity,
   date-quality counts, first posting within 365 days (exploratory), the flag-negative-or-missing subset, and the share
   of trials with the FDA-regulated-drug flag.
4. **Added reporting (post hoc).** Raw-agreement bootstrap CIs; blind-referee re-grade results with a sensitivity using
   the referee's grades for the two disputed pairs; sponsor-cluster bootstrap; one-reclassification fragility;
   unassessable by phase; packet display limits; articles dated before primary completion.
5. **Privacy scanner hardened.** It now scans `referee/` recursively, covers every lead sponsor and collaborator in both
   downloaded cohorts, decodes compressed PNG international-text chunks, and has a positive control for the
   single-word journal class. Plain English words and their plurals are not treated as identifiers.
6. **Wording.** "Pre-registered" -> "locally frozen". "Floor on detectable contradictions" is replaced by "operational
   measure of detected discrepancies" because the referee showed that a strict lower bound would need assumptions
   about false positives and linkage. "Submission" and "posting" are now kept apart. Keyword flags are named
   "peptide-keyword flag" and "generic-keyword proxy".

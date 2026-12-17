# Response to the independent referee (Arm B conclusion impact)

Referee verdict: ACCEPT_WITH_EDITS (`REFEREE_ARM_B_IMPACT_CODEX.md`). All four required edits are applied below. Local research only: nothing was committed, pushed, posted or uploaded. This file holds aggregates only, with no paper-level identifiers or blind IDs.

The pre-referee outputs are kept unchanged in `private/pre_referee_v1/`. `RUBRIC_FROZEN.md` is byte-identical (SHA-256 `fcb672be…`, re-checked).

## Edit 1: claims match the rubric and the adjudication

- **The two 3b-only edge cases are ruled under the frozen rubric (deviation D4).** The full reasoning and packet evidence are in `private/ratings/rulings_D4.json`; the summary is in report §3.6. The ruling hash is in `FREEZE_MANIFEST.json`.
  - **Arithmetic case: moved to Tier 1.** The stated ratio, the table totals and the prose aggregates all agree on one value for the conflicting component. Only the printed component conflicts. That meets the rubric's cosmetic definition, read together with decision rule 3. Cosmetic items are Tier 1 anywhere in the paper.
  - **Point-outside-interval case: stays Tier 3 (3b).** The rubric defines a plausible resolution as deciding which printed value is right. Keeping either the estimate or the bound moves the other headline value by more than 2 pp. A two-field repair is outside that definition and is listed as a limitation. The zero-bound second item has no defined relative reference, so it is carried as [2, 3] and is not decisive.
- **Estimates refreshed.** All estimates, tables and `results/summary.json` were regenerated through `04_finalize.py` → `03_estimate.py` → `06_build_summary.py`.
  - Tier 3 count: 6 → 5 papers.
  - All items: 2.04 % → 1.56 %, with pooled CP 0.44–4.23 %.
  - Research articles: 2.40 % → 1.68 %, with pooled CP 0.40–5.35 %. These match the referee's 1.56 % and 1.67 %; the 0.01 gap in the second is rounding.
  - The pre-ruling result is kept as sensitivity S6 and reproduces the earlier figures exactly.
  - S1 and S4 move to 4.95 % and 4.88 % of all items, since the reclassified paper no longer counts as Tier 3.
- **Reader-facing Tier 3 label** is now "primary or headline result affected", in the figure, the tables and the `summary.json` label map. The rubric's internal tier names are unchanged.
- **Strict 3a is labelled "strict final classifications":** 1 paper overall (non-research), 0 research articles. The following are now reported:
  - the 4 disputed 3a ratings among the 7 Tier 2/3 splits, all research articles, as sensitivity S2b: 2.37 % overall and 2.90 % research;
  - the pooled binomial interval for strict S2: 0.012–2.61 % overall and 0–2.63 % research, used wherever the research zero is discussed.
- **Primary row** is labelled "frozen rubric + logged deviation D1 (adopted after the initial ratings, before adjudication) + ruling D4". §3.5 now says D1 came after the initial ratings.
- **Scenario spans.** The 2–7 % / 2–10 % spans became about 1.6–7 % / 1.7–10 % after D4. They are labelled as ranges across specified classification scenarios. The claim that Tier 3 width is "mostly model-family disagreement, not sampling error" was removed. The report now says the comparisons do not separate the two sources.

## Edit 2: actual weights and uncertainty model

- **New §2.4** reports the family-stratified inverse-inclusion sensitivity, with weights 915/140, 384/59 and 6/1:
  - pre-ruling Tier 3: 2.04 % overall and 2.45 % research;
  - any-confirmed: 32.07 % and 46.90 %;
  - post-ruling Tier 3: 1.56 % and 1.71 %.

  It also states the pooled expansion approximation and the research-domain calibration to 812 / 127.
- **The pooled CP interval** was renamed from "exact stratified CP" to "pooled CP (binomial working model)". The text and code now say it is exact under that model, and that coverage for the actual family-stratified design is approximate. The summary key is now `pooled_clopper_pearson_95ci_binomial_working_model`, and D2 notes the rename.
- **Bootstrap FPC difference.** §2.3 and the `summary.json` interval notes now explain it:
  - the joint bootstrap randomizes the phase-1 census and resamples unflagged outcomes binomially, with no FPC;
  - the census bootstrap fixes the census strata and applies the FPC to the unflagged stratum, under a pooled-draw approximation.
- **Interval guidance aligned.** The opening figure now follows the §2.3 rule, with each line labelled by its interval:
  - joint bootstrap for Tiers 1 and 2 and the headline;
  - pooled CP for Tier 3 and Tier U.

  Before, the figure quoted the joint bootstrap for Tier 3 while §2.3 recommended the CP interval.

## Edit 3: aggregate descriptions

- **Core versus unflagged Tier 3 is now reported as sparse and inconclusive.** The figures are 2/41 (4.9 %) against 3/200 (1.5 %), or 4/200 (2.0 %) before D4, with Fisher p = 0.20 (0.27). The claim that "scanner flagging does not track impact" was removed.
- **Tier 1 subtype counts** are reconciled, with explicit rules:
  - both raters marked all items cosmetic: 24;
  - both marked all items baseline-only: 23;
  - 1 paper is in both groups;
  - adding "neither rater marked all items cosmetic" gives 19.

  The earlier 18 used "neither rater marked any item cosmetic". The paper moved by D4 is counted separately. The counts and rules are in `summary.json` under `tier1_subtypes`.
- **Corpus description aligned.** The limitations now match the opening scope: BMJ 961 items, Lancet family 411, JAMA family 7 (under 1 %), and NEJM with no valid bodies. The earlier text said JAMA was not represented.

## Edit 4: blinding and privacy descriptions

- **Blinding** is now described as bibliographic-metadata masking (journal, DOI, PMC ID, PubMed ID).
  - Registry-like strings occur in 37 of 100 dossiers and 41 of 100 packets, using the scanner's pattern. A broader pattern gives 38 and 42.
  - Zero rating inputs contain their own paper's DOI, PMC ID or PubMed ID.
  - The briefs required local files only, with no web access.

  The figures are in §3.1, limitation 9 and `summary.json` (`raters.blinding_check`).
- **Privacy scanner.** The claim that it checks "every fraction and interval string" was replaced with an accurate list and a coverage-limits paragraph (§7): title-length and surname-length thresholds, eponym and dictionary exemptions, the two numeric patterns, claim openings only, listed registry formats only, and no paraphrase detection. The scanner itself was strengthened:
  - every 40-character title window is checked, not every fifth;
  - the registry pattern adds DRKS, UMIN and EU clinical trials register number formats;
  - this response file is a scan target.

## Edit 5: privacy re-scan

`code/05_privacy_scan.py` was re-run after all edits on `ARM_B_CONCLUSION_IMPACT.md`, `results/summary.json`, `RUBRIC_FROZEN.md`, `FREEZE_MANIFEST.json` and this file. Result: zero paper-level identifiers (`results/privacy_scan.json`, `pass: true`).

## Other changes

- **Deviation D5** logs the sensitivities added after unblinding at the referee's request: S2b, S6, the family-stratified weights and the pooled CP on sensitivity rows.
- **Limitations** now include the post-hoc, non-blind nature of ruling D4, and the single-value definition of a plausible resolution.
- **Unchanged:** agreement statistics, adjudication counts and the any-confirmed rows. Their reproduction was verified against the backup.

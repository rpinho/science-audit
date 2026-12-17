# Response to referee R1

Thanks to the referee. The recomputation (every primary number, CI, kappa and side-metric value reproduced, freeze
hashes and adjudication rule checked) is the part of this review that matters most, and it passed. The requested
changes are almost all about interpretation and reporting. I accepted nearly all of them. The frozen final categories
and the frozen primary analysis are unchanged and still reported first. Changes are recorded as Amendment A4 in
`AMENDMENTS.md`.

## Part 1 (blind re-grade, 22 pairs)

20 confirmed, 2 disputed, 6 reading-error flags in individual ratings (none changed a final category).

- **P093** (final 3, referee 2). The 11.4% arm-N gap compares the registry's outcome-specific count with the paper's
  broader analysis set. The frozen rubric's arm-N rule has no exception for population definitions, and both raters
  graded 3 with "analysis population" as the explanation. So this is a dispute about how to apply the rubric, not a
  misread number. Under protocol section 12 the final category stays. The referee's view is reported, and a sensitivity
  with its grade is added.
- **P102** (final 3, referee 4). I checked the packet: the registry gives the primary contrast with a 95% CI that
  includes zero and p < 0.0001, while the paper's CI excludes zero. That is most likely a sign slip in the registry entry.
  The written rubric makes a CI conflict category 4. The adjudicators split 3/4, and the frozen least-claim rule gave 3.
  The final category stays. The report now says this plainly, and S5 plus the referee-grade sensitivity count it as 4.
- Sensitivity with both referee grades: P1 5/60 vs 16/60, difference -18.3 points (95% CI -31.5 to -4.7), Fisher
  p = 0.015; S1 0/60 vs 1/60. Added to `results/summary.json` (`referee_R1_blind_regrade`) and the report table.

## Part 2 required edits

1. **Sponsor effect vs trial mix.** Accepted. Used the referee's wording in the short answer and the trial-mix section.
   Adjusted results are labelled exploratory, and the report no longer says "most of the gap" goes with trial mix.
2. **Universal significance-agreement claim.** Accepted. That sentence was wrong: for most mismatched pairs
   significance could not be compared. Replaced with the referee's wording, and P093 and P102 are addressed
   individually (above and in the report).
3. **Floor framing.** Accepted in substance. The brief asked for a floor framing, but the referee is right that a strict
   lower bound needs assumptions about false positives and linkage. P1 is now described as an operational measure of
   detected discrepancies with no established bound on true prevalence. Panel B is titled "Detected registry-paper
   discrepancies" and the figure footnote uses the referee's wording.
4. **Blinding integrity.** Accepted. Used the referee's replacement paragraph and removed the reassurance sentence. "Identity
   was blinded" became "direct identifiers were targeted for redaction, but complete identity masking was not
   established". The referee's independent screen counts and the builder's zero-hit scan are both reported.
5. **Unassessable pairs.** Accepted. Added unassessable counts by phase and stratum, the 6-outcome display cap (7
   records, 3 graded as discrepancies), the 6 records with extra participant-flow periods, and the 20 articles dated
   before primary completion.
6. **Date treatment.** Accepted. The 77 pre-completion submissions (39/38) and their handling are stated, the 0-365-day
   sensitivity (33.8% vs 20.8%) is stored in `results/side_metric.json` and reported, and the 4 posting-before-submission
   records are noted. The KM 422/423-day boundary is explained in the report.
7. **Submission vs posting.** Accepted. The side metric now says "first results submission" throughout. First posting
   within 365 days is added as an exploratory endpoint (7.4% vs 7.5%).
8. **FDA subset, legal language, disposition dates.** Accepted. Used the referee's wording for all three. Added the share
   carrying the FDA flag (62.3% vs 32.5%) and the flag-negative-or-missing subset (17.9% vs 8.8%). The panel C reference
   now says it shows the full-cohort curves.
9. **Keyword flags.** Accepted. Renamed "peptide-keyword flag" and "generic-keyword proxy" in the report and figure. Used
   the referee's definitions. The single false-positive term is described as an unaudited manual look.
10. **Freeze reporting.** Accepted. "Pre-registered" became "locally frozen". The A2 description now matches the
    amendment (one format check, headers and token counts). The selected-field download is documented as A4.1.
11. **Agreement CIs and power.** Accepted. Raw-agreement bootstrap CIs added (77.5-90.0%, 84.2-95.0%). I re-enumerated
    the exact Fisher power and got the referee's values (73%, 65%, 60%, 54%). The frozen note is kept next to the
    correction.
12. **Privacy certification.** Accepted. The scanner now:
    - scans `referee/` recursively;
    - covers every sponsor and collaborator in both cohorts;
    - decodes compressed PNG international text (unit-tested);
    - has a positive control for the single-word journal class.

    Re-run after all referee files and revisions existed: see `results/privacy_scan.json`.

## Optional suggestions

- Sponsor-cluster bootstrap: done (post hoc). 46 sponsor clusters per group, largest 4; P1 difference 95% CI -30.7 to
  -2.9 points.
- One-classification fragility: done and reported (p 0.053 / 0.062).
- Assessability by phase and publication-before-completion counts: done.
- Flow diagram: added as a table in Methods.
- Final manifest: a run record hashing the final code and public outputs is appended to `FREEZE_MANIFEST.json`. The
  original freeze entries are unchanged.
- Blinded validation of categories 1, 2 and 5 for false negatives: not done in this round. Stated as a limitation
  (the referee re-graded positive grades only).

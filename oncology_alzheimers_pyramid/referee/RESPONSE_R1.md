# Response to referee round 1 (Codex, blind; verdict MAJOR)

All changes below were made after unblinding and are recorded as D4 in FREEZE_MANIFEST.json. None changed the main
estimates; they change wording, add sensitivity analyses and add checks.

1. **S5 depends on LLM judgment.** Accepted. "Reproduce from the code alone" removed. S5 is now described as
   checker-listed items that models verified, and the write-up says scan nominations decided adjudication routing.
   A sentence beside the table says all intervals condition on the final model labels.
2. **Confirmation rule overstated.** Accepted. New section "How a paper's final label was set" describes all three
   routes. New sensitivity S8 requires at least one item confirmed by both raters or both adjudicators for every positive
   paper: 69.0/13.8 and 61.4/8.6 (any/Tier 3). One of 71 agreed papers reached the same positive outcome through
   different items.
3. **Flag verification.** Accepted. 54/60 is now labelled descriptive (it includes scan findings), with the
   design-weighted shares (95.0%, 91.7%). Item-level flag confirmation now reports a paper-clustered bootstrap
   (64.2–87.4, 47.5–75.0), the 3 unresolved items per cohort and the 4-flag-item cap.
4. **Missing rulings.** Accepted. 08_finalize.py now asserts one adjudication record per expected paper, no duplicate
   refs, every to_rule ref present in both adjudicators, and final units equal to the frozen sample with matching
   stratum counts. 13_validate_and_flow.py publishes the counts (results/validation_counts.json): 220/220 units, every
   listed item rated exactly once by both raters, 348/348 rulings present once in each adjudicator, 0 extras.
5. **Floor language.** Accepted. "Floor" is scoped to detected discrepancies under the audit definition, with an
   explicit statement that sampling error and possible false confirmations mean it is not a guaranteed lower bound.
   "The true share is higher" removed. S2/S7 called sensitivity analyses, not bounds. The table now shows the share
   with any confirmed item touching a primary/headline number (48.9%, 34.2%) next to Tier 3, and 3a/3b are spelled out.
6. **Post-freeze record.** Accepted. Addendum C in the manifest gives final hashes of every script, brief and result
   file, explains the run_rater.sh (D2 locks) and run_adjudicator.sh (locks and scratch-folder rename, before any
   adjudication) hash changes, corrects D0c (05_sample.py existed at freeze and was hashed then; D0a explains its
   changed hash; 06–08 were written after the freeze), and records that 09_estimate.py was edited after unblinding
   (environment overrides used for a dry run on mock data, S7, and the D4 additions) without a saved pre-S7 copy. The
   write-up has a "Changes after the freeze" section.
7. **Estimator conventions.** Accepted; documented under Limitations (fractional Kish counts, beta-quantile
   Clopper–Pearson, zero-variance fallback, fixed checkable fraction for all-paper intervals).
8. **Rounding and "most".** Accepted. S5 oncology is 27.3 and S_HIGH oncology 76.0, rounded once from full precision;
   "Most were Tier 1" replaced by "Tier 1 was the largest tier among them (13 of 29 and 13 of 25)".
9. **Labels.** Accepted. Rows now name the denominator and interval method; the sensitivity heading says point
   estimates; source JSONs are cited; the e-publication explanation for 27 pre-2020 JATS years is removed; a cohort
   flow is published (results/corpus_flow.json). The fetch stops at the target by design, so oncology exclusions are
   reported for the 1,018 examined papers and the 12,624 unexamined candidates are reported as such.
10. **279 units.** Accepted. Now called confirmed adjudication rulings, counted per ruling, with the double-count and the
    exclusion of agreed items stated; the 83%/93% figures are labelled binary verdict agreement.
11. **Privacy scan coverage.** Accepted. The write-up states the exact coverage (non-hidden text files; author names
    longer than 6 characters; titles of 4+ words; NCT numbers for registries; images not scanned) and that the positive
    control briefly placed a real identifier in a temporary file under results/, deleted at once.

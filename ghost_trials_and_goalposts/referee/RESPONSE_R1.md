# Response to the independent referee

The referee audited the first completed analysis. The earlier results, figure, report and grading records are retained privately. The main report, JSON files and figure present the revised analysis.

1. **Publication linkage.** We retrieved the PubMed XML for the two records flagged by the referee and confirmed that each mentions the corresponding trial number. We reconciled the saved validation candidates against the census publication map, including candidates that previously lacked an XML check. Additional confirmed links were incorporated before reapplying the seeded sample. The apparent-ghost count fell from 6,760 to 6,716. The reconciliation was repeated until the refreshed validation searches yielded no further confirmed sample links.
2. **Stricter publication definition.** A link now qualifies only when the fetched record supplies an eligible date and publication type. Missing metadata no longer counts as proof of an eligible result. The stricter definition is reported alongside the original conservative census definition.
3. **Packet blinding.** The original automated check missed identifying references and observed results. We kept clinical definitions where possible and removed the descriptions from five packets with documented result or trial-conduct disclosures. We rebuilt all 180 packets, corrected the baseline wording to include start-day registration, and used an independent follow-up to identify remaining issues. Exact edits removed 118 passages from 49 packets. The subsequent verification matched all 180 packet hashes, found all 118 passages absent, and found zero remaining direct disclosures in its spot-check.
4. **Renewed grading.** The original 180 grades were superseded. Both raters graded the rebuilt sample in fresh processes. For the last round of explicit edits, the changed packets received fresh grades and adjudication where required. Unchanged prompts were matched by SHA-256 before their ratings were reused. The original and revised aggregate analyses are stored separately.
5. **Part A verification.** Codex completed the frozen second verification on the reconciled sample. The original conservative tie rule was applied. The expanded verification was built from the revised negative verdicts and used the same two raters and adjudication rule. The referee’s disputed historical publication matches are discussed below.
6. **Search depth and ranking.** The report gives the original 20-hit query cap, year-only ranking and abstract limits. The new expanded sensitivity pages through specific queries that hit the cap, up to 200 candidates per query. It uses actual available dates for recency ties and keeps the 40-candidate review limit. The broader title-word query retains its original limit.
7. **Bootstrap.** The revised Part B estimates use the original seed for every category and timing definition. Identical estimators now use common draws. The analysis and figure were rebuilt from those estimates.
8. **Reporting.** The report distinguishes the 2015–2022 calendar-year restriction from four full years of follow-up. It describes the control-only drug group, distinguishes registered enrollment types, and includes exact binomial intervals in the Part A results. The domain prevalence is the weighted count in each category divided by the weighted count of eligible trials. The significance comparison gives both versions of the sponsor-stratified test and explains the sparse data.
9. **Reproduction.** The scripts document the saved ingredient database, obtain registry annotations with the census on a clean start, reconcile the PubMed candidate cache, and rebuild expanded packets from the current original verdicts. The analysis rejects stale expanded verdicts. The final packet exceptions and verified XML records stay in the private inputs.
10. **Privacy.** We anonymized the drug example in the amendments and broadened the automated check to include more trial titles, investigator names, ingredient names and paginated publication candidates. The final scan includes this response and the referee report.

## Historical disputed verdicts and effect of the revisions

The referee disputed two original positive matches and one positive match in the first expanded sensitivity. These were reviewer judgments. The revised primary and expanded estimates use the frozen dual-verifier and adjudication rules.

| Historical packet label | Revised original judgment | Revised expanded judgment |
|---|---|---|
| GV049 | No | No |
| GV092 | No | Yes |
| GV041 | No | Yes |

The expanded verification found results for 32 of 100 trials. If the two expanded matches corresponding to historically disputed cases are counted as unpublished, that falls to 30 of 100. The associated estimates become about 4,701 trials and 801,859 registered enrollments. This sensitivity leaves the original verification unchanged.

## Revised headline estimates

The Part B estimate changed from 18.4% to 18.6% after the redaction and renewed grading. The revised 95% interval is 13.5% to 24.1%. The revised analysis has 38 substantive grades and 180 rated trials.

The corrected census has 6,716 apparent ghosts and 1,039,630 registered enrollments in those trials. The original verification found results for 20 of 100 sampled trials. The expanded verification found results for 32 of 100.

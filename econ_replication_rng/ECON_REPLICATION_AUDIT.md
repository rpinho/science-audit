# Auditing Public Economics Replication Archives: Deep Stata/R RNG Forensics and Internal Data Discrepancies Across Top Economics Journals

### Abstract

A frozen protocol ranked 1,712 released deposits from 5 economics journal collections on Harvard Dataverse. Inspection reached 200 eligible deposits after screening 397 in seeded order. The checks looked for direct pseudorandom sequences, identical or affinely related numeric columns, inconsistent printed summaries, and referenced inputs requiring review. 137 deposits triggered at least one screen. The blinded decision rules left candidates unresolved in 137 deposits. Underlying discrepancy prevalence remains unestimated.

### Sample and scope

The unit was a dated archive deposit. The date window covered 2020 through December 17, 2026. The public search enumerated journal collections and the access endpoint supplied released files at pinned dataset versions. The study included a deposit when inspection found both a readable replication script and a usable table. Large archives, restricted files, unsupported formats, and analysis caps reduced coverage. The sample describes bounded inspection of eligible public deposits in the verified collections, with unknown coverage of the wider literature. The study used the documented public endpoints and did not execute archive scripts. [Search API](https://guides.dataverse.org/en/latest/api/search.html) · [Data Access API](https://guides.dataverse.org/en/latest/api/dataaccess.html)

The screen processed 522 tabular files, 759 tables or spreadsheet sheets, 4,212,109 table rows, 3,431 scripts, and 254 README files. The study reached the frozen target. Deposits without both usable materials under the caps were outside the analyzed sample. Static checks can identify a reference that needs inspection, but determining whether a package runs end to end would require a suitable environment and access to its inputs.

### Prespecified screens

- **Random streams.** The compiled scanner compared eight consecutive stored values at binary32 precision under Stata KISS32 and MT64, with 110 seeds per generator, and one R default Mersenne Twister seed. It searched zero-based offsets through 4,999,999. It recovered 10 of 10 injections and produced 0 hits in 2,305 negative-control windows across 28 real measurement columns. Independent reference code generated the Stata injections and four comparisons passed against published Stata prefixes. Control sensitivity applies to the tested seeds, storage precision, draw order, and offsets. Transformed or reordered draws fall outside the validated conditions. [Stata random-number functions](https://www.stata.com/manuals/fnrandom-numberfunctions.pdf) · [Stata seed manual](https://www.stata.com/manuals/rsetseed.pdf) · [R RNG documentation](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Random.html)
- **Identical and rescaled series.** The screen compared 153,947 pairs with identical finite-row support within tables or sheets. Wide tables can contain columns for different groups, regions, or periods. The check has limited coverage of long-format group comparisons, independently stored series, and near-duplicates outside the frozen tolerance.
- **Printed summaries.** The parser recognized 571 summary rows. It linked 0 rows to complete readable source data with a matching observation count. Raw comparisons covered unweighted mean, standard deviation, minimum and maximum when identifiable. Specialized table formats, weighted summaries, estimates, and ambiguous analysis samples had limited coverage.
- **Replication inputs.** A static scan compared literal recognized input references with packaged filenames and recognized build outputs. It recorded documented confidential or licensed dependencies and explicit repository restrictions separately in the blinded decision ledger. Unresolved references may be generated intermediates, external public resources, working-directory conventions, or inputs missing from the public deposit.

### Screen frequencies

| Check | Flagged / evaluable | Observed | Wilson 95% | Clopper–Pearson 95% |
| --- | ---: | ---: | ---: | ---: |
| RNG stream match | 0 / 105 | 0.0% | 0.0%–3.5% | 0.0%–3.5% |
| Exact or affine columns | 40 / 158 | 25.3% | 19.2%–32.6% | 18.7%–32.8% |
| Printed summary feasibility | 0 / 4 | 0.0% | 0.0%–49.0% | 0.0%–60.2% |
| Linked summary mismatch | 0 / 0 | — | — | — |
| Input reference for review | 119 / 200 | 59.5% | 52.6%–66.1% | 52.3%–66.4% |

The denominator changes with evaluability. Each numerator counts a deposit once per check, before adjudication. Binomial intervals summarize the observed coverage. Collection dependence, non-evaluability, inspection limits, and reviewer uncertainty remain outside these intervals.

### Candidate adjudication

| Check | Candidate records | Unresolved records |
| --- | ---: | ---: |
| RNG stream match | 0 | 0 |
| Exact or affine columns | 195 | 191 |
| Printed summary feasibility | 0 | 0 |
| Linked summary mismatch | 0 | 0 |
| Input reference for review | 1,547 | 1,535 |

The identity-masked decision rules recorded 6 declared-simulation candidates, 4 documented derivations, 6 documented access dependencies, 0 repository-restricted inputs, and 1,726 unresolved candidates. A dossier may contain a series match, a pair of columns, a printed row, or a static reference. Case counts and package counts answer different questions. A deterministic reviewer applied the blinded rules. Case-level confirmation would require independent subject-matter review of provenance. Planned simulations and documented access conditions are outside the discrepancy outcome.

### Interpretation

The inspection establishes which flags the bounded tests detect, with explicit denominators and machine-verifiable controls. The results address screen frequencies. Discrepancy prevalence, end-to-end replication, and author intent remain outside the supported conclusions. A version-pinned audit, masked evidence, and a privacy-screened aggregate report support local reproduction of these scope-limited results.

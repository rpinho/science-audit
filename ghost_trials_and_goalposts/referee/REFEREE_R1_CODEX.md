# Independent referee report

**Recommendation — major revision before acceptance**

The principal census arithmetic and the Part B history comparisons are reproducible. The most consequential finding is a failure of blinding. I found actual trial results, treatment names, protocol codes and other identifying information in the packets used for grading, despite the reported zero-hit scan. I also found two apparent ghost trials with contradictory publication-linkage evidence in the private search cache.

The study is salvageable. Its current claims of successful blinding and full adherence to the frozen analysis require correction.

## Scope and independence

I conducted a read-only audit using independent Python calculations and direct inspection of the supplied records, packets, ratings, analysis code and public outputs. I did not execute the study pipeline, contact external services, or create, modify or delete files.

All seven frozen inputs match their SHA-256 hashes in `FREEZE_MANIFEST.json`. The recorded census download began five seconds after the recorded freeze. The manifest establishes consistency with the saved frozen inputs, although its empty run-record list limits independent verification of the subsequent processing chronology.

## 1. Arithmetic

### Part A — census

I reconstructed publication linkage from the 27,961 registry records and 32,003 cached PubMed records, independently of the analysis code and its prepared census table. I checked eligibility, duplicate records, sponsor assignments, registry results, eligible references, indexed registry-number mentions and registered enrollment.

| Quantity | Independent result | Assessment |
|---|---:|---|
| Eligible census trials | 27,961 | Matches |
| Registered enrollment | 9,957,754 | Matches |
| Posted registry results | 14,918 | Matches |
| Registry-linked publications | 14,221 | Matches |
| PubMed-linked trials | 14,609 | Matches |
| Any publication | 15,432 | Matches |
| Results or publication | 21,201 | Matches |
| G1 apparent ghosts | 6,760 | Matches saved linkage |
| G1 share | 24.1765% | Matches |
| G1 enrollment | 1,043,991 | Matches |
| G1 enrollment share | 10.4842% | Matches |

All 27,961 reconstructed G1 classifications agree with `private/census_table.jsonl`.

| Sponsor class | Trials | G1 | G1 share | G1 enrollment |
|---|---:|---:|---:|---:|
| Industry | 12,742 | 2,456 | 19.2748% | 544,994 |
| Academic/NIH | 15,177 | 4,293 | 28.2862% | 498,608 |
| Other/unclassified | 42 | 11 | 26.1905% | 389 |

The industry and academic registry-results shares are 68.46% and 40.67%. Their publication shares are 58.33% and 52.59%. The report rounds these correctly.

I also reproduced the exclusion of Phase 1/2 trials, the enrollment-size sensitivity, the three-year restriction, the 2015–2022 restriction, and the 253 unposted-results annotations covering 28,580 enrolled participants. The disease-by-sponsor percentages and adjusted enrollment values in figure panels A and B agree with the underlying table.

### Discrepancies and qualifications

**G1 linkage inconsistency.** The expanded validation cache contains two PubMed candidates explicitly flagged by the study's own XML parser as mentioning the corresponding registry number. Neither candidate appears in the census publication cache or the relevant search batch.

| Packet | Original G1 enrollment | Candidate rank in expanded cache |
|---|---:|---:|
| GV015 | 30 | 71 |
| GV098 | 94 | 16 |

Both records predate the analysis cutoff. G1 admits mentions in any publication type, including reviews.

If those cached flags are confirmed, the G1 census becomes **6,758 trials and 1,043,867 enrolled participants**, with 4,291 academic ghosts and an unchanged industry count. The academic share becomes 28.2730%.

Both packets belong to the original validation sample. Correcting the census would change two members of the seeded sample of 100. The adjusted estimates therefore require a fresh calculation after resolving linkage.

The underlying raw XML is absent, so I could verify the contradictory cached flags but could not independently reparse these two records.

**G2 publication eligibility.** Applying the frozen requirement for a qualifying publication date and type gives **7,490 trials and 1,209,260 enrolled participants**. The published outputs give 7,488 and 1,207,560. The difference comprises two trials enrolling 1,200 and 500 participants.

The implementation accepts an unavailable registry-linked publication record as qualifying for G2. This conservative exception is undeclared and cannot establish the required date or publication type. These figures use the original census linkage, before resolving the separate G1 issue.

**Follow-up description.** The 2015–2022 sensitivity is correctly calculated at 5,951/24,997, with 915,544 enrolled participants in apparent ghosts. Its description as having at least four years of follow-up is incorrect. There are 192 trials completed after December 17, 2022, including 68 apparent ghosts enrolling 21,189 participants. A genuine four-year restriction gives **5,883/24,805 (23.72%)**, with 894,355 apparent-ghost enrollments.

**Enrollment qualification.** The census contains 27,651 actual, 298 estimated and 12 unspecified enrollment types. Among G1 trials, 141 have estimated enrollment totaling 19,012 participants. The JSON includes the overall type counts. The write-up should include them and characterize the totals as registered enrollments.

**Drug category label.** The reported 5,501 trials in the “no drug intervention” group include 216 records with a registered drug intervention that the algorithm excluded as control-like. Of these, 32 are G1 ghosts. The actual number with no registered drug intervention is 5,285. The label overstates what the classification establishes.

### Validation arithmetic

I independently regenerated the seeded sample. Its membership and order match all 100 saved sample records.

| Analysis | Published | Published enrollment / sample enrollment | Adjusted trials | Adjusted enrollment |
|---|---:|---:|---:|---:|
| Frozen verdict procedure | 23/100 | 2,896/13,075 | 5,205 | 812,756 |
| Both ties counted NO | 21/100 | 2,370/13,075 | 5,340 | 854,755 |
| Expanded search | 33/100 | 4,116/13,075 | 4,529 | 715,343 |

All three sets of saved arithmetic match.

For the primary adjustment, [journal name redacted]-weighted publication fraction is 22.1491%. I reproduced the adjusted trial interval of 4,586–5,689 and the adjusted enrollment interval of 664,668–937,614.

These are valid calculations conditional on the supplied classifications and original census membership.

### Part B — cohort and grading

The downloaded frame contains 11,710 records. Excluding 14 records outside the two sponsor strata leaves 6,744 industry and 4,952 academic trials. I regenerated the first 600 seeded records per stratum and obtained exactly the stored cohort.

| Quantity | Industry | Academic/NIH | Total |
|---|---:|---:|---:|
| Sampled | 600 | 600 | 1,200 |
| Usable history | 593 | 597 | 1,190 |
| Retrospective | 91 | 100 | 191 |
| Prospective | 502 | 497 | 999 |
| Net primary-outcome change | 485 | 456 | 941 |
| Measure or timeframe change | 453 | 407 | 860 |
| Description only | 32 | 49 | 81 |
| Number of primary outcomes changed | 125 | 106 | 231 |
| Confirmed post-completion edit | 446 | 392 | 838 |
| Unresolved timing | 37 | 51 | 88 |
| During trial only | 2 | 13 | 15 |

The unweighted net-change share is **941/999 = 94.1942%**. The frame-weighted share is 94.5664%. Both match the report.

I reconstructed the four amended rating strata and verified the seeded membership of all 180 graded trials.

| Rating stratum | Eligible | Graded | Category 1 | Category 2 | Category 3 | Category 4 |
|---|---:|---:|---:|---:|---:|---:|
| Industry, during | 2 | 2 | 1 | 1 | 0 | 0 |
| Industry, late/unclear | 483 | 82 | 40 | 31 | 9 | 2 |
| Academic, during | 13 | 13 | 7 | 5 | 1 | 0 |
| Academic, late/unclear | 443 | 83 | 24 | 32 | 27 | 0 |
| **Total** | **941** | **180** | **72** | **69** | **37** | **2** |

No arithmetic mismatch was found in the reported Part B counts.

## 2. PubMed ghost validation

I inspected the original packets and both sets of verifier decisions. I independently evaluated every original YES and drew 15 NO packets using Python's seeded random sampling over sorted NO packet IDs, with seed 20261217.

I applied the frozen requirement for evidence of results from the specific trial. I treated shared subject matter and investigator overlap as insufficient when the candidate lacked trial-specific evidence.

### Independent judgments

| Packet group | Reviewed | Agreement | Disagreement |
|---|---:|---:|---:|
| Original YES | 23 | 21 | 2 |
| Random original NO | 15 | 15 | 0 |
| **Total** | **38** | **36** | **2** |

Overall agreement with the saved final verdicts was **94.7%**.

**YES judgments I support**

GV001, GV014, GV016, GV020, GV024, GV032, GV037, GV042, GV050, GV054, GV061, GV067, GV073, GV075, GV076, GV078, GV080, GV086, GV090, GV097, GV098.

Some matches remain uncertain, particularly GV020, GV061, GV078 and GV086. Their distinctive design or outcome details support the linkage despite missing information or enrollment differences.

**YES judgments I dispute**

| Packet | My judgment | Reason |
|---|---|---|
| GV049 | NO | The candidate describes a differently specified intervention and a smaller cohort. The packet does not establish that it is a secondary analysis of the registered comparison. |
| GV092 | NO | The candidate lacks abstract text, sample size, intervention schedule, outcome details and trial dates sufficient to identify this particular experiment. |

These are exactly the two unresolved adjudication ties. The study correctly applied its frozen tie rule. My disagreement concerns the evidentiary judgment, not the mechanical application of the rule.

**Random NO judgments I support**

GV012, GV094, GV053, GV063, GV008, GV045, GV060, GV028, GV006, GV052, GV007, GV010, GV059, GV082, GV030.

I screened the 211 candidate entries in these 15 original packets, examining the plausible near-matches more closely. GV082 illustrates the ranking problem particularly well. The original packet supports NO, whereas the expanded packet supplies convincing evidence for YES.

### Expanded validation

I additionally reviewed the ten newly positive expanded packets. Nine appear supportable. I dispute **GV041** because the candidate combines samples from two studies and the supplied evidence does not establish separately reported results from the study under review. The frozen rubric expressly excludes pooled analyses without separate trial results.

The expanded sensitivity should retain its procedural verdict while disclosing this uncertainty.

### Search coverage and implementation

The positive-control calculation is correct. All 173 single-query publication records were recovered across 150 trials. One trial had 15 single-query records and 16 mapped records, yielding zero binary trial-level disagreements.

However, the validation search has additional limitations beyond those disclosed in A8.

- The original search recorded 3,829 distinct candidate hits across 100 trials and retained 1,364 entries for review. Two packets contained no candidates.
- Of 538 recorded search calls, 159 returned exactly the implemented maximum of 20 hits. Seventy-seven trials reached this limit on at least one search.
- The original procedure ranks by publication year within query-count ties. Using available full dates would change the top-15 membership in 64 of 100 expanded-cache reconstructions.
- The expanded search returned 3,828 hits. Ten packets had different original-ranked candidate sequences between the two search runs.
- Of the 77 rechecked packets, 37 had more than 40 hits. Eighteen had more than 40 specific-search hits alone.

The expanded sensitivity is useful, but it does not exhaust the specific candidate literature. The frozen requirement to retain all search results was not implemented at the retrieval stage.

The primary validation remains provisional under A4. Both original verifiers and adjudicators are from the same model family. I verified 98 initial agreements and both tie resolutions.

## 3. History-diff parsing

I independently reconstructed the baseline and current outcome comparisons for **all 1,190 usable histories**, exceeding the requested random minimum.

For each trial, I checked the archive index for contiguous version numbers, parsed cached version dates, compared them with the current start date, and selected the highest eligible cached version. For prospective records I verified that the next version, when applicable, was dated after the start.

I independently normalized ordered outcome measures, timeframes and descriptions using Unicode normalization, HTML decoding, markup removal, markdown handling, ordered-list cleanup and alphanumeric comparison.

| Check | Independent result |
|---|---:|
| Baseline-version mismatches | 0 |
| Retrospective-status mismatches | 0 |
| Version-zero date disagreements | 0 |
| Nonmonotonic cached version dates | 0 |
| Net-change disagreements | 0 |
| Change-point disagreements | 0 |
| Timing disagreements | 0 |
| Observed reversions | 0 |

I reproduced all reported prospective deterministic flags, including 763 measure-title changes and 700 timeframe changes.

### Encoding and negative control

Among the 593 prospective same-date archive/current pairs:

- 323 differed in raw outcome text.
- 272 contained HTML entities.
- 136 contained markdown escapes.
- 106 contained markup.
- **Zero differed after independent normalization.**

These encoding categories overlap.

The saved pre-list-normalization history contained six same-date discrepancies and 943 prospective net changes. The amended normalization reduces those figures to zero and 941. The evidence supports amendments A1 and A11.

### Full-history validation

I regenerated the seeded 40-trial selection and compared every adjacent archived version after baseline.

| Check | Independent result | Reported |
|---|---:|---:|
| Archived versions examined | 882 | 882 |
| Prospective histories with bisection | 32 | 32 |
| Retrospective histories | 8 | 8 |
| True prospective archived changes | 38 | 38 |
| Missed changes | 0 | 0 |
| Spurious changes | 0 | 0 |
| Baseline disagreements | 0 | 0 |
| Net-change disagreements | 0 | 0 |

Nineteen of these 40 histories had a nonzero baseline version.

The full-history check supports the parser. It does not establish a zero population miss rate. With zero misses among 38 observed change points, the simple two-sided exact upper confidence limit is approximately 9.3%, before accounting for within-trial dependence.

The archive ended before the start date for one prospective trial. It was classified as changed and was outside the rating sample. This limitation is disclosed.

One additional wording issue affects the grading instructions. Seventy-eight prospective trials had an exact-day baseline submission on their start date, including 13 graded trials. The packets describe these baselines as registered before the trial started. The frozen rule permits registration on the start date, and the packet wording should reflect that distinction.

## 4. Blinding integrity

**The blinding requirement failed.**

I checked all 180 packets against the recorded scan hashes and independently reconstructed the input hashes for all 360 primary ratings and 62 adjudications. Every hash matched.

The following disclosures therefore occurred in the actual rating inputs.

### Observed trial results

| Packet | Final category | Disclosure |
|---|---:|---|
| P001 | 2 | Observed treatment-failure counts, including a treatment-specific count |
| P082 | 3 | Explicit absence of dose-limiting events during an initial study period |
| P102 | 2 | Explicit absence of several observed adverse-event outcomes |
| P167 | 1 | Observed response count, denominator and percentage |
| P133 | 3 | Arm termination and resulting nonreporting of an outcome |

The first four are clear outcome-result disclosures. P133 exposes conduct and reporting information that can influence judgment.

### Other disclosures

My independent scan used the registry census, frame, current records, archived records, cached literature and the saved ingredient/product database. I manually reviewed candidate matches to distinguish identifying terms from generic medical language.

| Disclosure type | Examples |
|---|---|
| Named treatments, products or sufficiently distinctive product codes | P021, P048, P051, P058, P106, P107, P125, P150, P173, P175 |
| Protocol identifiers or named study references | P056, P099 |
| Named commercial assessment products | P101, P161 |
| Complete calendar date | P176 |
| Author or bibliographic citation remnants | P015, P076, P139 |
| Named organizations within scales, guidance or outcome definitions | P008, P023, P026, P052, P061, P063, P069, P073, P076, P085, P120, P122, P125, P140, P142, P146, P147, P156, P158, P160, P166, P168, P173 |

Several named organizations are associated with standard instruments or clinical criteria. Their identification risk is lower than exposure of the actual trial sponsor. Nevertheless, the frozen packet rule prohibits organization names.

I also found recognizable treatment abbreviations in several additional packets. I excluded those ambiguous cases from my main count.

I found no clear surviving standard registry number, unredacted numerical p-value, complete trial title or verified trial-investigator full name. P055 retains a partial title-like phrase with the intervention names removed.

Using the explicit disclosures listed above gives **at least 43 distinct affected packets**, including 12 of the 37 category-3 packets. Those 12 account for approximately **6.33 percentage points of the reported 18.41% weighted prevalence**. This quantifies exposure to the problem, not the magnitude or direction of resulting bias.

The automated scan reports zero hits because its dictionaries and patterns do not cover these cases adequately. It does not systematically detect outcome results embedded in descriptive text. The supplemental cross-corpus review also missed several recognizable treatment names and citations.

A13 improved the original packets but did not resolve the problem.

## 5. Independent grading spot-check

I applied the frozen net-change rubric to 16 category-3 packets and 12 category-1/2 packets. I examined primary states and secondary-outcome lists, including whether apparent additions were simply elaborations of existing measurements.

### Final category 3

| Packet | My grade | Assessment |
|---|---:|---|
| P015 | 3 | Agree. Survival component removed from the endpoint. |
| P035 | 3 | Agree. Separate primary events demoted in favor of a composite endpoint. |
| P041 | 3 | Agree. Response replaced by freedom from recurrence or progression. |
| P049 | 3 | Agree. Different cognitive construct became primary. |
| P053 | 3 | Agree. Secondary endurance measurement promoted. |
| P063 | 3 | Agree. Multiple primary outcomes removed or demoted. |
| P077 | 3 | Agree. Additional safety and treatment-modification outcomes introduced. |
| P079 | 3 | Agree. Multiple cognitive domains replaced with a narrower endpoint. |
| P089 | 3 | Agree. Primary and secondary physiological concepts exchanged. |
| P107 | 3 | Agree. Distinct additional primary detection outcomes introduced. |
| P110 | 3 | Agree. Multiple original outcomes no longer primary. |
| P116 | 3 | Agree. Former secondary assessment incorporated into the primary comparison. |
| P118 | 3 | Agree. The safety endpoint loses previously specified clinical components. |
| P127 | 3 | Agree. Additional physiological outcomes promoted or added. |
| P133 | 3 | Agree. Safety removed as a primary outcome. |
| P139 | 3 | Agree. Treatment-use failure replaced by a symptom score. |

Agreement was **16/16**. Some decisions, particularly P015, P107 and P118, depend on interpretation of incompletely defined baseline concepts. I consider category 3 defensible in each.

### Final categories 1 and 2

| Packet | Saved | My grade | Assessment |
|---|---:|---:|---|
| P001 | 2 | 2 | Agree. Follow-up and calculation changed. |
| P009 | 2 | 2 | Agree. Safety window shortened. |
| P022 | 1 | 1 | Agree, with low confidence. Vague safety concept specified in detail. |
| P038 | 2 | 2 | Agree. Response assessment changed to lesion-count change. |
| P043 | 2 | 2 | Agree. Assessment horizon changed. |
| P054 | 2 | 2 | Agree. Follow-up substantially shortened. |
| P072 | 1 | 1 | Agree. Existing time point clarified. |
| P136 | 1 | 1 | Agree. Reference event specified. |
| P162 | 1 | 2 | Disagree. The maximum observation period changed from 36 months to 1,195 days, with an explicit residual observation period. |
| P167 | 1 | 1 | Agree. Same conversion outcome and assessment time. |
| P174 | 1 | 1 | Agree. Event measurement clarified. |
| P176 | 2 | 2 | Agree. Follow-up shortened. |

Agreement was **11/12**, giving **27/28 overall**.

P162 was a split adjudication resolved through the prescribed least-claim rule. The procedural result is correct. My substantive interpretation favors category 2.

These checks support the general application of the category rubric. They cannot eliminate the need for renewed grading of improperly blinded packets.

## 6. Statistical audit and protocol compliance

### Two-phase prevalence estimation

I independently evaluated each graded trial's weight using the actual frame and rating-stratum sizes.

The first-phase probabilities are \(600/6744\) and \(600/4952\). The second-phase probabilities are \(2/2\), \(82/483\), \(13/13\) and \(83/443\).

The estimated prospective-history domain size is 9,744.3867. Dividing each inverse-probability-weighted category total by the estimated domain size gives the following results.

| Category | Independent estimate | Published estimate |
|---|---:|---:|
| Wording only | 38.7350% | 38.7% |
| Timeframe or metric | 36.0673% | 36.1% |
| Substantive | 18.4053% | 18.4% |
| Unassessable | 1.3589% | 1.4% |

The substantive estimate is 10.5602% for industry and 29.1969% for academic trials. Their difference is −18.6367 percentage points.

These calculations match the saved outputs. Technically, the overall prevalence is a ratio of two Horvitz–Thompson total estimates, generally described as a Hájek-type domain estimator. Its weighting is appropriate for the intended population, though an exact unbiasedness claim for the ratio would be unwarranted.

I verified all deciding transition sequences and independently reproduced 24 confirmed post-completion substantive moves, 25 including unresolved timing, and 34 using any confirmed later edit. No deciding transition sequence was incomplete. The corresponding weighted estimates agree with the report.

### Bootstrap

Enrollment-weighted validation bootstrap correctly resamples trials and recalculates the enrollment ratio in every replicate. I reproduced the saved 10,000-replicate percentile intervals for all three validation analyses.

The Part B bootstrap resamples all 600 cohort records within each sponsor stratum, then independently resamples graded records within their four rating strata. Its structure follows the frozen description.

**Undeclared seed deviation.** The prevalence bootstrap uses category-dependent seed offsets. Category 3 uses 20261220. The frozen protocol and configuration specify 20261217 throughout.

| Category-3 quantity | Reported bootstrap CI | Frozen-seed recomputation |
|---|---:|---:|
| Overall | 13.174–23.800% | 13.240–23.937% |
| Industry | 4.664–17.579% | 4.666–17.567% |
| Academic | 20.353–38.059% | 20.518–38.313% |
| Industry minus academic | −29.608 to −7.360 pp | −29.668 to −7.672 pp |

The published intervals reproduce exactly using the implemented offsets. The deviation has little substantive impact but should be corrected. It also explains why identical strict and transition-only point estimators have different reported bootstrap intervals.

A separate methodological limitation concerns the two fully sampled rating cells. Resampling their grades introduces phase-two variation even though they were censused within phase one. The ordinary bootstrap also omits finite-population corrections. I recommend a design-based variance sensitivity alongside the frozen bootstrap.

### Agreement

I reconstructed the four-category confusion matrix from the original paired ratings.

| Rater A \ Rater B | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| 1 | 57 | 21 | 0 | 0 |
| 2 | 1 | 57 | 8 | 0 |
| 3 | 0 | 1 | 33 | 0 |
| 4 | 0 | 0 | 0 | 2 |

- Raw agreement was 149/180, or 82.7778%.
- Cohen's kappa was 0.737585.
- The paired bootstrap 95% interval was 0.648401–0.819872.
- Of 31 disagreements, 15 ended in adjudicator agreement and 16 in least-claim resolution.

All agree with the saved analysis. The disagreements are directional, particularly the 21 versus one disagreement between categories 1 and 2. This deserves discussion.

### Wilson and Clopper–Pearson intervals

I checked 61 Part A Wilson intervals and 49 paired Wilson/exact interval entries in Part B using independent binomial calculations. All agreed within numerical tolerance.

For the validation share of 23/100:

| Method | Independent 95% interval |
|---|---:|
| Wilson | 15.8433–32.1544% |
| Clopper–Pearson | 15.1732–32.4859% |

Both match the report.

The frozen protocol calls for both interval types for proportions. The Part A breakdown JSON supplies Wilson intervals alone for its 61 tabulations. The missing exact intervals should be added or the reporting exception documented.

### Significance comparison

I independently read the primary-outcome analysis fields from the 95 eligible comparison records and found 18 parseable p-value entries distributed across eight trials. I found five additional primary analysis entries without p-values.

| Group | Significant | Nonsignificant | No usable p-value |
|---|---:|---:|---:|
| Substantive move | 1 | 4 | 32 |
| No detected edit | 0 | 3 | 55 |

The independent results are:

- Difference of 20.0 percentage points.
- Newcombe 95% interval of −38.4894 to 62.4465 percentage points.
- Two-sided Fisher exact \(p=1.000\).
- Continuity-corrected sponsor-stratified test \(p=0.723674\).
- Uncorrected sponsor-stratified test \(p=0.157299\).

The reported corrected test agrees. Only one sponsor stratum contributes nonzero information to that test. The reported absence of a finite pooled odds-ratio estimate is appropriate.

The continuity correction was not specified in the frozen protocol, although it is disclosed in the write-up. Given the sparse table, both versions should be presented, with the exact comparison emphasized.

The separate deterministic sponsor comparison also reproduces. The difference is 4.8630 percentage points, its Newcombe interval is 1.9764–7.8894 points, and two-sided Fisher \(p=0.00106543\).

### Additional protocol and reproducibility findings

The history-source changes, encoding corrections, retrospective handling, timing merger, grading top-up and interim validation checker are covered by amendments.

The following additional issues remain:

1. The retrieval limit of 20 per validation query, abstract truncation and year-only recency ranking are insufficiently documented.
2. The G2 missing-publication exception and bootstrap seed offsets are absent from the amendments.
3. A4 leaves the planned Part A second checker deferred. Its provisional status is appropriately disclosed.
4. The complete pipeline script does not obtain the required ingredient database, run the expanded validation workflow or generate the separate registry annotations from a clean start. The deferred-checker script also omits the expanded verification stage. Both can consequently reuse stale sensitivity outputs.
5. The report says all later changes are dated amendments while also presenting exploratory registry annotations outside the amendment list. These are labeled exploratory, which partially addresses the issue.

## 7. Privacy of public outputs

I inspected all four results JSON files, the write-up, the visible figure and its metadata, and the contents of `referee/`. The referee directory was empty at the time of inspection.

I independently searched for registry and publication identifiers, checked normalized text against registry and literature dictionaries, and manually assessed apparent dictionary matches. The broader comparison included 47,577 normalized trial-title prefixes, 19,021 organization terms, 19,377 person-name terms, 39,223 intervention-name terms and 8,719 ingredient/product terms.

**I found no confirmed prohibited identifier in the requested public output set.**

The published privacy scan records nine files, zero hits, and successful detection of all 14 positive-control types. Its PNG check covers embedded text chunks. I additionally inspected the rendered figure itself and found no identifying labels.

There are two qualifications.

- The automated dictionaries for investigators, interventions and titles are partly restricted to the closely reviewed trials. Positive-control success does not establish comprehensive detection.
- `AMENDMENTS.md`, which the automated scanner includes in its wider scan, contains an explicit drug name in the A2 example. I confirmed that name against the registry intervention corpus. It falls outside the user-specified public output set, but it contradicts the broader zero-hit assurance. It should be anonymized before distributing the protocol materials.

The eventual referee report and response must be scanned after inclusion. The existing scan cannot cover those future files.

## Required edits

1. **Resolve the contradictory linkage evidence for GV015 and GV098.** Reconcile the complete validation candidate cache with the census publication map, determine whether additional G1 records are affected, regenerate the seeded validation sample if needed, and recompute all dependent estimates.
2. **Correct G2 eligibility.** Require affirmative date and publication-type evidence for qualifying links. Report the conservative missing-record convention as a sensitivity analysis if retained.
3. **Repair blinding and repeat affected grading.** Remove observed results, treatment names, product codes, study references, organization names, citations and calendar dates from all affected packets. Review all 180 packets with supplementary independent checks. Obtain fresh dual ratings and adjudication wherever the input changes, then regenerate the estimates.
4. **Correct the blinding claim.** Document the original false-negative scan and the number of packets requiring renewed grading. Preserve the original and revised analyses for comparison.
5. **Complete the deferred Part A verification under A4** before presenting the validation-adjusted findings as final. Rebuild and recheck the expanded sensitivity using the revised original verdicts. Preserve the frozen tie rule and report the disputed matches separately.
6. **Document validation retrieval and ranking limitations.** Record the 20-hit retrieval caps, available abstracts, truncation rules and year-only ranking. Provide a supplementary analysis using actual available publication dates and adequately paginated specific searches.
7. **Restore the frozen bootstrap seed** for all prevalence and timing estimates. Regenerate the JSON, tables and figure using common bootstrap draws for identical estimators.
8. **Correct reporting discrepancies.** Fix the four-year follow-up claim, the control-only drug-intervention label, and the before-start wording. Report estimated and unspecified enrollment counts, supply the missing Part A exact intervals, and explain the domain ratio estimator.
9. **Repair clean-start reproducibility.** Include the database acquisition or documented prerequisite, registry annotations, expanded validation and correct re-verification sequence. Prevent analyses from silently incorporating stale sensitivity files.
10. **Complete the privacy review.** Anonymize the named drug in A2, extend the dictionary coverage, and repeat the public scan after the referee report and response are included.

## Optional suggestions

1. Report a design-based variance sensitivity accounting for fully sampled rating cells and finite-population sampling.
2. Provide the uncorrected stratified significance test alongside the corrected result. Keep the significance comparison explicitly inconclusive.
3. Add uncertainty bounds for the history-parser validation and distinguish the 32 bisection histories from the 40 full-history records throughout.
4. Report sponsor-specific validation shares descriptively. The original sample contains 6/38 industry and 17/61 academic YES verdicts, providing useful context for the common adjustment assumption.
5. Add an immutable aggregate manifest of the final analysis inputs, packets, ratings and public outputs to strengthen the reproducibility record.

**ACCEPT WITH REQUIRED EDITS**

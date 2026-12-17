# Independent Round 2 referee report

VERDICT: ACCEPT

I audited the revised report, aggregate outputs and figure against the Round 1 report and the authors’ response. I used the locally saved source records, packet inputs and model outputs. The frozen protocol, configuration, prompts and common code all matched their recorded hashes.

## Part A. Missing public trial results

I rebuilt the publication link map from the saved PubMed records and applied the conservative definition directly to the registry census. A trial qualified when it had neither posted registry results nor a linked publication in the registry references or PubMed map. The reconstructed flags and enrollment counts matched the census table for every trial. The stricter publication definition now requires a fetched record with an eligible date and publication type. The reconciliation log records zero additional confirmed sample links in its final pass.

| Analysis | Trials with a publication recovered in validation | Estimated trials without results in the sources searched | Registered enrollment |
|---|---:|---:|---:|
| Census before validation, 27,961 trials | — | 6,716 | 1,039,630 |
| Original validation | 20 of 100 | 5,373 | 845,311 |
| Expanded sensitivity | 32 of 100 | 4,567 | 790,351 |

The 100 records matched the seeded sample from the reconciled census. The expanded pass covered exactly the 80 original negatives and added 12 positives. I reconstructed both raters’ and both adjudicators’ input hashes wherever applicable and reapplied the conservative tie rule. The published estimates and intervals reproduced from the verdicts and enrollment counts. The trial adjustment uses the fraction of trials found published, while the enrollment adjustment uses the fraction of sampled enrollment in those trials. The report describes the search limits and the response gives the sensitivity to the disputed expanded matches.

## Part B. Changes to primary outcomes

- All 180 rebuilt packets matched their recorded hashes. I checked that all 118 exact passages identified for removal across 49 packets were absent. The all-packet scan returned zero hits. A supplementary cross-corpus dictionary and pattern check and a targeted reading found zero confirmed remaining direct disclosures. Clinical criteria and measurement descriptions remain visible where needed to grade the outcomes.
- All 360 primary ratings and all 64 required adjudications matched reconstructed prompt hashes for the revised packet text. The runner configuration and saved records document Claude Opus and Codex grading. I reapplied the decision rule and reproduced the 180 final grades, including 38 substantive moves.
- Direct inverse-probability weighting gave 18.6300% overall, 9.3868% for industry and 31.3446% for academic or government sponsors. The industry minus academic contrast rounds to −22.0 percentage points. The frozen-seed bootstrap reproduced the published 95% intervals of 13.5% to 24.1% overall and −32.8 to −10.9 percentage points for the contrast. These estimates apply to prospectively registered trials with complete archived histories in the study population.
- The revised text documents the original blinding failure, rerating, eligibility, common bootstrap draws, enrollment categories and sparse significance comparison. The reproduction instructions identify the saved registry annotations, publication records and packet edits required to reconstruct the final analysis locally. All 34 existing tests passed.

## Public-output privacy

I checked the report, aggregate JSON files, protocol and amendments, referee documents, and both the rendered figure and its embedded text. I found zero confirmed trial, paper, sponsor, investigator or drug identifiers in the shareable files. The execution transcript, which contains private diagnostic output, was moved into the private referee directory before the final scan. The automated scan covers the Round 2 report and uses positive controls. The privacy receipt records its scope and results.

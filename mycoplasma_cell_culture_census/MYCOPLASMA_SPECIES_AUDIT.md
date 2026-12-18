# Mycoplasma and host species in public cell-line RNA-seq

## 2020–2026 human and mouse cancer and stem-cell cultures

The cohort, sequence verification, and disclosure review are complete.

## Calibration and the discordant project

The reference panel comprises 6,036,291 exact 31-mer markers from eight microbial targets and three mammalian hosts. The amended gate retained the original positive and pure-host controls. It added 13 distinct BioSamples from two independently tested culture projects to the 19 concordant negative runs. The resulting negative set spans 5 projects. All six pure-host controls returned the expected host call.

| Control measure | Agreement | Observed rate | Wilson 95% CI | Clopper–Pearson 95% CI |
| --- | ---: | ---: | ---: | ---: |
| Microbial sensitivity | 17/17 | 100.00% | 81.57%–100.00% | 80.49%–100.00% |
| Specificity against original negative labels | 19/28 | 67.86% | 49.34%–82.07% | 47.65%–84.12% |
| Specificity in the amended negative set | 32/32 | 100.00% | 89.28%–100.00% | 89.11%–100.00% |
| Specificity in the supplemental negative set | 13/13 | 100.00% | 77.19%–100.00% | 75.29%–100.00% |

All nine discordant samples came from one project that reported negative testing in its paper Methods and archive growth protocols. Each sample showed *M. hyorhinis* non-rRNA marker support in the 3 MiB screen and in the 12 MiB prefix, including the deep-only reads. An independent full-read check found 62 exact coding reads across 3–10 distinct genes per run in the screen and 216 across 13–29 genes per run in the deep-only reads. None matched GRCh38 or GRCm39 end to end in either orientation. The archived libraries contain sequence consistent with *M. hyorhinis*. The sequence evidence cannot establish whether organisms were alive or when or where the signal arose. The specificity interval describes agreement within the observed control set. Runs from the same project may be correlated, and validation was concentrated in one documented microbial species.

## Archive scope and verification

The archive query reconciled 3,700,763 runs across 168 date windows. Indexed culture and lineage terms nominated projects for XML review. The review required affirmative in vitro culture and baseline evidence and excluded in vivo material, xenografts, intentional mycoplasma infections, and other ineligible samples. Projects lacking indexed culture evidence and runs with unavailable or ambiguous XML can be missed. The estimates describe this metadata-detectable, host-balanced sample under the archive-year quotas.

Selection used archive year, a fixed seeded hash, and distinct projects, with equal human and mouse enrollment. The sequence workflow used verified HTTP 206 ranges and Python zlib to stream complete records in memory. An evaluable microbial assay required at least 10,000 records long enough to contain two distinct 31-mers. Barcode-only files can be too short for that assay. Triggered primary runs were checked at 12 MiB, with separate assessment of reads beyond the screen, and an independent sibling was checked when available. Disclosure was assessed from linked archive XML and Europe PMC abstracts and Methods when accessible. Known negative assays and disclosed confirmed findings are non-events for the undisclosed endpoint. Unresolved findings are represented in the bounds.

Supporting reads contain at least two distinct retained k-mers without competing support in that marker panel. A confirmed microbial finding requires at least 10 non-rRNA supporting reads per 100,000 complete reads and at least three separate non-rRNA bins in the screen, deep prefix, and deep-only primary records. Host confirmation requires at least 99% dominant host-marker support, at least 100 nuclear reads across three genes, and at least ten mitochondrial reads across two loci with at least 95% mitochondrial dominance. The screen and the overlapping part of the deep prefix must have the same read-sequence order hash.

Selected 500 projects. Verified screening responses were available for 465 primary runs. The selected primary lacked a compatible standardized FASTQ path in 28 projects. In 9 projects an otherwise readable file had too few reads long enough for the marker assay.

A second eligibility review based on XML replaced 11 projects and changed the ranked primary in 5 retained projects. The same seed and quotas were applied to the corrected eligibility frame. The corrections used metadata only.

The ranked eligibility check found 0 missing or unmatched XML records among the reviewed runs. Among selected projects, 12 had unresolved eligibility for a run carrying the other host label, 0 had an ambiguous earlier-year run, and 251 had an ambiguous run with higher selection priority. These runs lacked affirmative evidence for the eligible cohort. The supplementary aggregate rank checks quantify this limitation by stratum. All 452 selected siblings with verified distinct BioSamples had distinct canonical sample identities.

| Archive year | Human projects | Mouse projects |
| --- | ---: | ---: |
| 2020 | 36 | 36 |
| 2021 | 36 | 36 |
| 2022 | 36 | 36 |
| 2023 | 36 | 36 |
| 2024 | 36 | 36 |
| 2025 | 35 | 35 |
| 2026 | 35 | 35 |

The review assessed 128 projects that triggered deeper checks. Verified deep primary and sibling responses were available for 100. Disclosure records were requested for 31 projects with findings that met sequence confirmation criteria. Species counts can overlap. Direction estimates use the evaluable projects labeled as the corresponding host. Bounds assign all missing and unresolved projects to non-event at the lower bound and to event at the upper bound.

Across microbial species, review classified 19 findings as undisclosed, 0 as disclosed, and 11 as unresolved. For host findings, the corresponding counts were 2, 1, and 1. All 22 conclusive decisions matched the sealed project, sample, and experiment identities in the cached XML.

The transfer retry pass covered 79 projects and recovered 28 primary screening ranges, 23 deep-primary ranges, and 24 sibling ranges.

Primary host evidence was insufficient for 55 projects. In a further 35 projects the primary FASTQ was unavailable or the transport failed.

## Undisclosed mycoplasma signal

| Group | Events / known | Prevalence | Wilson 95% CI | Clopper–Pearson 95% CI | Missing | Unresolved | Bounds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Overall | 18 / 410 | 4.39% | 2.79%–6.83% | 2.62%–6.85% | 45 | 45 | 3.60%–21.60% |
| Human | 9 / 208 | 4.33% | 2.29%–8.02% | 2.00%–8.05% | 17 | 25 | 3.60%–20.40% |
| Mouse | 9 / 202 | 4.46% | 2.36%–8.25% | 2.06%–8.29% | 28 | 20 | 3.60%–22.80% |
| 2020 | 4 / 65 | 6.15% | 2.42%–14.78% | 1.70%–15.01% | 2 | 5 | 5.56%–15.28% |
| 2021 | 0 / 64 | 0.00% | 0.00%–5.66% | 0.00%–5.60% | 3 | 5 | 0.00%–11.11% |
| 2022 | 5 / 64 | 7.81% | 3.38%–17.02% | 2.59%–17.30% | 3 | 5 | 6.94%–18.06% |
| 2023 | 2 / 57 | 3.51% | 0.97%–11.92% | 0.43%–12.11% | 1 | 14 | 2.78%–23.61% |
| 2024 | 2 / 58 | 3.45% | 0.95%–11.73% | 0.42%–11.91% | 11 | 3 | 2.78%–22.22% |
| 2025 | 4 / 53 | 7.55% | 2.97%–17.86% | 2.09%–18.21% | 13 | 4 | 5.71%–30.00% |
| 2026 | 1 / 49 | 2.04% | 0.36%–10.69% | 0.05%–10.85% | 12 | 9 | 1.43%–31.43% |
| Mycoplasma hyorhinis | 15 / 414 | 3.62% | 2.21%–5.89% | 2.04%–5.91% | 45 | 41 | 3.00%–20.20% |
| Mycoplasma arginini | 2 / 450 | 0.44% | 0.12%–1.61% | 0.05%–1.60% | 45 | 5 | 0.40%–10.40% |
| Mycoplasma fermentans | 1 / 455 | 0.22% | 0.04%–1.23% | 0.01%–1.22% | 45 | 0 | 0.20%–9.20% |
| Mycoplasma hominis | 0 / 455 | 0.00% | 0.00%–0.84% | 0.00%–0.81% | 45 | 0 | 0.00%–9.00% |
| Mycoplasma orale | 1 / 452 | 0.22% | 0.04%–1.24% | 0.01%–1.23% | 45 | 3 | 0.20%–9.80% |
| Mycoplasma salivarium | 0 / 453 | 0.00% | 0.00%–0.84% | 0.00%–0.81% | 45 | 2 | 0.00%–9.40% |
| Mycoplasma pirum | 0 / 452 | 0.00% | 0.00%–0.84% | 0.00%–0.81% | 45 | 3 | 0.00%–9.60% |
| Acholeplasma laidlawii | 0 / 454 | 0.00% | 0.00%–0.84% | 0.00%–0.81% | 45 | 1 | 0.00%–9.20% |

## Undisclosed host-species mismatches

| Group | Events / known | Prevalence | Wilson 95% CI | Clopper–Pearson 95% CI | Missing | Unresolved | Bounds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Overall | 2 / 409 | 0.49% | 0.13%–1.77% | 0.06%–1.76% | 90 | 1 | 0.40%–18.60% |
| Human | 2 / 209 | 0.96% | 0.26%–3.42% | 0.12%–3.41% | 41 | 0 | 0.80%–17.20% |
| Mouse | 0 / 200 | 0.00% | 0.00%–1.88% | 0.00%–1.83% | 49 | 1 | 0.00%–20.00% |
| 2020 | 0 / 60 | 0.00% | 0.00%–6.02% | 0.00%–5.96% | 12 | 0 | 0.00%–16.67% |
| 2021 | 1 / 64 | 1.56% | 0.28%–8.33% | 0.04%–8.40% | 8 | 0 | 1.39%–12.50% |
| 2022 | 0 / 61 | 0.00% | 0.00%–5.92% | 0.00%–5.87% | 11 | 0 | 0.00%–15.28% |
| 2023 | 0 / 68 | 0.00% | 0.00%–5.35% | 0.00%–5.28% | 4 | 0 | 0.00%–5.56% |
| 2024 | 1 / 53 | 1.89% | 0.33%–9.94% | 0.05%–10.07% | 18 | 1 | 1.39%–27.78% |
| 2025 | 0 / 49 | 0.00% | 0.00%–7.27% | 0.00%–7.25% | 21 | 0 | 0.00%–30.00% |
| 2026 | 0 / 54 | 0.00% | 0.00%–6.64% | 0.00%–6.60% | 16 | 0 | 0.00%–22.86% |
| Human label, mouse signal | 2 / 209 | 0.96% | 0.26%–3.42% | 0.12%–3.41% | 41 | 0 | 0.80%–17.20% |
| Mouse label, human signal | 0 / 200 | 0.00% | 0.00%–1.88% | 0.00%–1.83% | 49 | 1 | 0.00%–20.00% |
| Human label, rat signal | 0 / 209 | 0.00% | 0.00%–1.80% | 0.00%–1.75% | 41 | 0 | 0.00%–16.40% |
| Mouse label, rat signal | 0 / 201 | 0.00% | 0.00%–1.88% | 0.00%–1.82% | 49 | 0 | 0.00%–19.60% |

Weighting the human and mouse estimates equally gave 4.39% for mycoplasma signal and 0.48% for host mismatches. The overall table rows pool evaluable projects and can have unequal host weights when data are missing. The binomial intervals apply to the counts in each row.

Host mismatch means the sequenced library has dominant support for an alternate mammalian species. Rat can appear as the observed alternate. Cohort projects carry a human or mouse label. The assay cannot determine the cause of a discrepancy.

Sequence evidence supported both human–mouse discrepancy directions in independent projects. The disclosure review classified those directions separately by inspecting the sampled conditions.


## Historical context

The 2015 survey found microbial signal in 52 of 484 cultured series (10.74%, Wilson 95% CI 8.29%–13.82%, Clopper–Pearson 95% CI 8.13%–13.85%) using a threshold of at least 100 mapped reads per million in one or more samples. The contemporary audit samples one primary library per selected BioProject, uses non-rRNA marker evidence and prefix confirmation, and classifies disclosure separately. Differences in the cohorts and detection rules preclude a temporal-trend estimate.

The observed project-level proportion was 6.35 percentage points lower than the historical series-level benchmark.

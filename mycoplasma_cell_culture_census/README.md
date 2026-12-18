# Mycoplasma and host-species mismatches in public cell-culture RNA-seq

[![v7.0.0 DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25380647.svg)](https://doi.org/10.5281/zenodo.25380647)

About **1 in 23** of the projects we could assess had undisclosed traces of Mycoplasma, bacteria that can silently contaminate lab cell cultures. We found the signal in **18 of 410 projects (4.39%)** from 2020–2026. The Wilson 95% confidence interval was **2.79%–6.83%**. If all missing and unresolved projects were counted first as no events and then as events, the range across the 500 selected projects would be **3.6%–21.6%**.

In **2 of 409 projects (0.49%)**, the main species signal in the archived reads differed from the stated host species and the discrepancy was undisclosed. Both were labeled human and showed predominantly mouse sequence.

One paper reported that its cultures tested negative. All **9 of 9** samples from that project showed sequence consistent with *Mycoplasma hyorhinis*. The sequence evidence leaves open when the signal arose, where it came from, and whether the bacteria were alive. The amended calibration agreed with **32 of 32** negative control labels across five projects. The original set agreed with **19 of 28** labels, and the supplemental set agreed with **13 of 13**.

![About 1 in 23 cell-culture projects had undisclosed Mycoplasma signal](figures/mycoplasma_species_eli5_card.png)

## Prior work

Olarerin-George and Hogenesch (2015, *Nucleic Acids Research* 43, 2535–2542) found Mycoplasma signal in 52 of 484 cultured RNA-seq series (about 11%). Park and colleagues (2019, *BMC Biology* 17, article 72) found significant Mycoplasma reads in 22 of 432 public RNA-seq samples in a set that included known positives. The 2021 Kmerator Suite paper also demonstrated species-specific detection on selected public RNA-seq samples. This audit adds a host-balanced, project-level estimate for a 2020–2026 archive sample, checks whether findings were disclosed and tests for host-species mismatches. The percentages reflect different cohorts, units and detection rules and cannot establish a trend. [2015 archive survey](https://academic.oup.com/nar/article/43/5/2535/2453278), [2019 follow-up](https://doi.org/10.1186/s12915-019-0690-0), [2021 Kmerator Suite](https://academic.oup.com/nargab/article/3/3/lqab058/6308460).

## What was checked

The audit drew human and mouse cancer or stem-cell culture projects from public archive records with affirmative evidence of eligible lab cultures. Only projects whose results could be classified contributed to the headline denominators. The archive search and year quotas define the population these numbers describe.

- [Full audit](MYCOPLASMA_SPECIES_AUDIT.md) · [Multi-panel PNG](figures/mycoplasma_species_audit.png)
- [Frozen protocol](PROTOCOL_FROZEN.md) · [Amendments](AMENDMENTS.md) · [Freeze manifest](FREEZE_MANIFEST.json)
- [Aggregate results](results/summary.json) · [Privacy scan](results/privacy_scan.json)
- [Marker index builder and scorer](src/marker_index.cpp) · [FASTQ parser](src/fastq_prefix.py)

The source files show how the marker index is built and scored and how reads are parsed. The release contains aggregate results. The source files require separately supplied inputs to rerun the analysis.

## AI assistance and review

Ricardo Pinho directed the audit. Codex CLI assisted with the analysis and a separate Codex CLI referee reviewed the redacted work. Round 1 requested major revisions. Round 2 returned **ACCEPT** after reviewing the amended audit. [Round 1](referee/REFEREE_R1_CODEX.md), [response](referee/RESPONSE_R1.md), [Round 2](referee/REFEREE_R2_CODEX.md).

## Citation

Pinho, R. (2026). *Mycoplasma and Host-Species Mismatches in Public Cell-Culture RNA-seq, 2020–2026* (v7.0.0). Zenodo. [10.5281/zenodo.25380647](https://doi.org/10.5281/zenodo.25380647)

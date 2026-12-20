# Tirzepatide vs semaglutide in openFDA FAERS

**3 of 14 signals met the robustness rule.** The rule could be evaluated for 14 signals.

| Signal | All pooled | All weight loss | All diabetes | Serious pooled | Serious weight loss | Serious diabetes | Holm p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Incorrect dose administered | 19 (17.9–20.2) | 27.7 (24.2–31.8) | 16.9 (15.8–18.1) | 2.03 (1.75–2.35) | 3.47 (2.55–4.71) | 1.73 (1.47–2.05) | 1.65e-09 |
| Gastroparesis / impaired gastric emptying | 0.218 (0.206–0.23) | 0.179 (0.152–0.211) | 0.28 (0.264–0.297) | 0.499 (0.47–0.53) | 0.688 (0.564–0.84) | 0.456 (0.428–0.485) | 0.00222 |
| Optic neuropathy / blindness composite | 0.132 (0.118–0.148) | 0.0623 (0.0484–0.0803) | 0.189 (0.166–0.215) | 0.363 (0.323–0.407) | 0.377 (0.292–0.488) | 0.36 (0.316–0.41) | 4.05e-15 |

Cells show ROR (95% Woolf confidence interval). Values above 1 indicate higher reporting odds for tirzepatide.

## Denominators

| Brand comparison | All reports, tirzepatide / semaglutide | Serious reports, tirzepatide / semaglutide |
|---|---:|---:|
| Pooled | 177,843 / 96,654 | 30,909 / 46,533 |
| Weight loss (Zepbound / Wegovy) | 80,740 / 25,919 | 5,819 / 11,451 |
| Diabetes (Mounjaro / Ozempic) | 97,103 / 70,735 | 25,090 / 35,082 |

Serious reports make up 17.4% of pooled tirzepatide brand matches and 48.1% of pooled semaglutide brand matches. Injection-site and device complaints can change the mix of reports in either denominator. Their contribution to this difference is unquantified because the snapshot lacks their joint counts with seriousness.

## Indication and calendar time

Among 14 evaluable all-report signals, 0 showed a strict Simpson reversal, where the pooled direction opposes both brand-pair directions. In 1, the two brand pairs pointed in opposite directions. The JSON includes Mantel–Haenszel estimates and a test of between-pair heterogeneity. Brand pairs approximate the intended indication. Patient indication, formulation and dose are unavailable in the margins.

- Weight loss (Zepbound / Wegovy) from 2024 onward accounts for 99.9% of tirzepatide and 87.0% of semaglutide reports in the pair. In that window, the year margins permit a direction either way for 10 of 14 signals.
- Diabetes (Mounjaro / Ozempic) from 2023 onward accounts for 94.7% of tirzepatide and 79.0% of semaglutide reports in the pair. In that window, the year margins permit a direction either way for 13 of 14 signals.

These windows begin in the first full calendar year after the later initial US approval in each pair. The JSON gives the ROR ranges compatible with each common-window margin. Signal-by-year counts are needed to estimate calendar-adjusted RORs. First receipt by FDA dates the report and can precede later changes to it. [US approval dates](https://www.cbo.gov/system/files/2024-10/60441-medicare-coverage-obesity.pdf) [openFDA field definitions](https://open.fda.gov/fields/drugevent_reference.pdf)

## Methods and interpretation

Each brand–signal count uses the union of exact MedDRA terms. The optic composite includes Blindness, and the sensory composite includes paraesthesia and several other symptoms. NAION-specific and allodynia-specific comparisons require narrower counts. Rybelsus and other cohorts are outside the requested comparisons. The source query matches the brand name and a suspect-drug code at report level. The aggregates cannot verify the named drug’s role or reaction attribution. Pooling sums brand totals. Cross-brand overlap is unknown.

The robustness rule uses both brand pairs under both denominators and the pooled serious-only comparison. All five must point in the same direction with 95% Woolf intervals excluding 1. The largest of their two-sided Fisher p-values is adjusted by Holm across 14 signals and must be below 0.05. The JSON includes every crude comparison and uncorrected Pearson p-value. For Woolf estimates, 0.5 is added to all cells if any cell is zero and both outcome categories occur. Nominal intervals and tests assume independent observations.

RORs measure the mix of reported reactions. Incomplete reporting, duplicate cases, reporting attention and differences in indication and case mix can affect RORs. Restricting to serious reports can itself introduce selection bias. The serious flag applies to the whole report and can reflect another reaction. FAERS lacks treated-patient denominators and cannot establish comparative incidence or causation. [FDA on interpreting FAERS](https://www.fda.gov/drugs/cder-conversations/understanding-cders-postmarket-safety-surveillance-programs-and-public-data)

## Reproduce

Live openFDA index last updated 2026-10-28.

`python3 analyze_tirz_vs_sema.py` with SciPy installed generates this report and `tirz_vs_sema_results.json`. A matching archived extract can supply a `signals_serious` mapping of signal keys to joint counts per brand via `--input`. With network access, `--live` collects new all-report counts, serious totals and serious-signal intersections together from openFDA. Those estimates describe the newly queried index. Use `--output-dir` to retain the original snapshot outputs when running live.

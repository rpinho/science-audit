# Tirzepatide vs. Semaglutide in FDA FAERS: Denominator, Indication, and Common-Window Audit

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25464391.svg)](https://doi.org/10.5281/zenodo.25464391)
[![License: CC-BY-4.0](https://img.shields.io/badge/License-CC--BY--4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

## One-Sentence Summary
Auditing **274,497** primary-suspect FDA FAERS reports across Mounjaro, Zepbound, Ozempic, and Wegovy (openFDA index `2026-10-28`) shows that **11 of 14** crude side-effect gaps vanish or flip once you control for non-serious denominator inflation (`17.4%` vs `48.1%` serious), matched indication, and the common `2024–2026` calendar window—leaving **3 robust signals** across both weight-loss and diabetes cohorts.

## Key Results (2024–2026 Common Calendar Window, Serious Reports Only)

Denominators (`receivedate:[20240101 TO 20261231]`, `serious:1`, `drugcharacterization:1`):
- **Tirzepatide (`N = 28,592` serious):** Mounjaro `22,807` · Zepbound `5,785`
- **Semaglutide (`N = 34,750` serious):** Ozempic `24,274` · Wegovy `10,476`

| Signal | Pooled ROR (95% CI) | Weight Loss (`Zepbound` vs `Wegovy`) | Diabetes (`Mounjaro` vs `Ozempic`) | Two-Sided Fisher `p` (Pooled) | Interpretation |
|---|---:|---:|---:|---:|---|
| **Ischemic optic neuropathy (NAION, narrow)** | **0.193** (0.164–0.226) | **0.162** (0.108–0.245) | **0.194** (0.162–0.231) | `4.43e-124` | ~5× lower reporting odds on tirzepatide (`173` vs `1,065` serious) |
| **Optic neuropathy / blindness composite** | **0.300** (0.267–0.337) | **0.348** (0.269–0.450) | **0.283** (0.247–0.323) | `3.85e-108` | ~70% lower reporting odds on tirzepatide (`355` vs `1,398` serious) |
| **Gastroparesis / impaired gastric emptying** | **0.389** (0.365–0.413) | **0.640** (0.524–0.782) | **0.327** (0.306–0.349) | `3.60e-221` | ~61% lower reporting odds on tirzepatide (`1,465` vs `4,241` serious) |
| **Incorrect dose administered** | **2.219** (1.876–2.625) | **4.036** (2.894–5.628) | **1.810** (1.489–2.200) | `1.71e-21` | 2.2×–4.0× higher reporting odds on tirzepatide (`386` vs `213` serious) |
| *Suicidal ideation (control)* | *1.052* (0.920–1.202) | *1.006* (0.791–1.280) | *1.141* (0.970–1.343) | `0.474` | **Vanishes** (`0.37` crude → `1.05` serious) |
| *Vomiting (control)* | *0.958* (0.911–1.007) | *1.088* (0.978–1.211) | *0.904* (0.854–0.957) | `0.094` | **Vanishes** (`0.53` crude → `0.96` serious) |
| *Pancreatitis (reversal)* | *1.749* (1.613–1.897) | *2.568* (2.189–3.013) | *1.541* (1.402–1.693) | `3.36e-42` | **Flips direction** (`0.53` crude → `1.75` serious) |

## Why Crude FAERS Comparisons Mislead
Across all reports (`N = 274,497`: `177,843` tirzepatide vs `96,654` semaglutide), **82.6%** of tirzepatide reports are non-serious (dominated by pen/injection-site/dosing complaints), versus **51.9%** for semaglutide. That massive denominator asymmetry pulls almost every crude reporting odds ratio (ROR) artificially below `1.0` for tirzepatide.

## Important Caveats
1. **Reporting odds, not patient incidence or causation:** FAERS lacks treated-patient denominators and cannot establish comparative incidence or causality.
2. **Notoriety and litigation bias:** Semaglutide (Ozempic/Wegovy) has received heavy media coverage and product-liability litigation around gastroparesis and NAION (following Hathaway et al., *JAMA Ophthalmology* 2024), which can inflate semaglutide reporting relative to tirzepatide.
3. **Report-level seriousness:** The openFDA `serious:1` flag applies to the whole case report and can be triggered by a co-reported event.

## Reproduce
```bash
# Full 14-signal, 5-gate robustness audit (all reports + serious-only + matched indication)
python3 analyze_tirz_vs_sema.py --live

# 2024–2026 common calendar window serious-only check
python3 common_window_2024_2026.py
```

## AI-Assistance Disclosure
Analysis scripts, statistical checks, and figure code were drafted and verified with AI coding assistants (Gemini, Codex) under author supervision, with all counts queried directly from the live openFDA FAERS API (`index 2026-10-28`).

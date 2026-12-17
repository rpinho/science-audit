# Referee report: Expanded third-party Conclusion-Impact Pyramid audit

Referee: Claude (Opus 5.5), independent adversarial pass. Date: 2026-12-16 (US Eastern).
Inputs, read-only: `EXPANDED_THIRDPARTY_IMPACT.md`, `results/summary.json`.
Scope: arithmetic and sampling, a live primary-source re-check of all 9 Blacklight Tier 3 papers and all 8 Psychology Tier 3 papers plus the 1 Tier U paper, and framing, tone and caveats.
The work was local research only: no outreach, posting, pushes or uploads. No paywall or CAPTCHA was bypassed. The referee did not open the third-party copy of a paywalled article that the report links (see B30).

## Verdict: **ACCEPT_WITH_EDITS**

The sampling, frames and statistics reproduce exactly. Every one of the 18 re-checked discrepancies and replays is real: 0 false positives in 18/18. The headline verification rates hold: 22/30 clean Blacklight replays and 30/30 Psychology confirmations.

The **Tier 3 counts in both arms are overstated**, though. The referee would move 2 or 3 of the 9 Blacklight Tier 3 calls and 2 of the 8 Psychology Tier 3 calls down to Tier 2, and the Psychology Tier U paper reads as Tier 1. Under the referee's tiers, the bold headline projection drops from 7.95% (4.23%–13.25%) to **5.96% (2.83%–11.12%)**. Several evidence cells also need factual corrections, and one source link has to be replaced. All of this can be fixed inside the document, so the verdict is not REJECT. The required edits below are mandatory before any external use.

---

## 1. Arithmetic, sampling and intervals (independently recomputed)

| Check | Result |
|---|---|
| Blacklight CSV SHA-256 (live re-download) | `5cf601c1…de6de6`, **matches** |
| Psychology ledger SHA-256 (live re-download) | `8c07b22e…ce1dce2`, **matches**; `generated_at` 2026-12-16T21:01:50.527710Z matches |
| Frame sizes | 500 rows, 500 unique links. 301 findings, 298 `paper_id`s. **Match** |
| `random.Random(20261217).sample(range(N), 30)` per arm | All 30 + 30 frame positions, DOIs and ledger ranks **match** summary.json and the MD tables, in draw order. One finding per sampled psychology paper **confirmed** |
| MD tables vs summary.json (60 rows: draw, position or rank, DOI, status, tier, evidence text) | **0 mismatches** |
| Tier and status tallies from per-paper records | BL 3/12/9/6, 22 clean / 2 fingerprint / 6 unresolved. Psych 9/12/8/1, 30 confirmed. **Match** |
| All 21 Wilson 95% intervals (z = 1.959963984540054) | Recomputed from scratch, **all match to <1e-12** |
| Projection: 0.298 × (8/30) and × Wilson endpoints | 7.947%, [4.226%, 13.245%], counts 79.5 [42.3, 132.5]. **Match**. The 9/30 scenario of 8.94% [4.97%, 14.27%] also **matches** |
| In-text recomputations spot-checked (P1, P2, P12, P14, P15, P17, P18, P20, P23, P29) | All **match** (e.g. pooled t p = 0.8165; F(1,161) = 6.09 → p = 0.01464; e^4.94 = 139.77) |

**Finite-population note.** Binomial Wilson, as the report discloses, is mildly *conservative* here: n = 30 drawn without replacement from N = 298, FPC factor 0.950.
- Wilson with an FPC-adjusted effective n of 33.25: Tier 3 cohort share 4.37%–12.97%.
- Exact hypergeometric: K ∈ [39, 134], i.e. 3.9%–13.4%.
- The report's choice is defensible and disclosed. Adding a single comparison sentence (optional edit O3) would pre-empt the question.

**Minor metadata inconsistency.** `summary.json` gives `sampling_python` as "CPython 3.15.2" and `analysis_runtime.Python` as "CPython 3.14.9". `random.sample` over a `range` is stable across these versions (the referee reproduced the draw on 3.15.2), but the two fields should be reconciled or explained (edit O1).

---

## 2. Live primary-source spot check: per paper

Every downloaded file's SHA-256 matched the producer's recorded hash, except where noted. The referee's re-replays used NumPy legacy `RandomState` and R 4.6.2 `set.seed`/`runif`. MATLAB `rand` was taken as `RandomState(5489 if s == 0 else s)` (verified against `rng(0)` → 0.8147, 0.9058, 0.1270). MATLAB `randn` used an independent ziggurat re-implementation validated against MathWorks-documented outputs for seeds 0, 1, 2 and 3, including a rejection path.

### 2a. Blacklight Tier 3 (9/9 re-checked)

| Draw | DOI | Producer's replay claim | Referee replay result | Disclosed simulation? | Producer tier | Referee tier |
|---:|---|---|---|---|:-:|:-:|
| B09 | 10.3389/fneur.2025.1602006 | R runif seed 123, "offset 79", 1+5U, 195/202 Group2 at 0.01 (195/266) | **Confirmed, with corrections.** Pre-LDL Group2 195/202 at draws 143–344; "offset 79" only aligns draw 79 with row 1 of the full 266-row column. Post-LDL Group2 196/202 (draws 707–908). Group1 48/64 and 56/64. The file's means and SDs equal Table 1. Mann–Whitney on the file gives p = 0.049 and 0.027, the abstract's values. The stream-only values give p = 0.89 and 0.23, so the non-matching values account for the reported associations. Blacklight's "71 further" was not reproduced (104 found) | No ("original contributions … included in … Supplementary material") | 3 | **3** |
| B11 | 10.1186/s13040-024-00368-y | MATLAB rand seed 0; HR offset 180 and T offset 240 under the stated affine maps; "neighboring files also align" | **Confirmed, with corrections.** HR 30/30 and T 30/30 exactly. At least 14/48 files are exactly feasible on the same stream at 30-aligned offsets. The BF/DS files and several HR/T files do not fit a single affine map, so "neighboring files align" is overstated, and Blacklight's 39/48 is not reproduced by this simple model. Tables 6 and 8 (Friedman χ², all mean ranks) **recompute exactly** from the files | No. Methods: "we exposed 30 randomly selected individuals … measured the people's vital signs"; informed consent stated | 3 | **3** |
| B14 | 10.1186/s13578-026-01562-7 | Seed-42 NumPy normals; col C rows 15–29 15/15 at offset 0 (μ ≈ 1, σ 0.23) | **Confirmed, and stronger than stated.** All 180/180 Part B values form one contiguous stream (offsets 0–179), with generator parameters equal to the printed Part A mean ± SD. The listed values do not give the printed statistics (S100A11 HSCR 2.16 ± 0.37 vs 2.34 ± 0.58 printed; r(S100A11, TLR4) = 0.505 vs 0.73). The MR allele-frequency allegation was not reproduced in a bounded search | No | 3 | **2** |
| B20 | 10.7717/peerj.21549 | Seed-42 NumPy normals, offsets 182 and 274, 25.64+8z and 29.89+7z, 60/60 each | **Confirmed exactly** (max residual 0.005). Means ± SD 26.0045 ± 8.2630 and 30.9378 ± 5.7039. Control r = 0.9975 to draws 0–59 but not exact. Sof-Lex **not** reproduced (seed 42 to 300k draws; seeds 0–599,999), so the producer was right not to count Blacklight's 180-value claim. ANOVA F = 10.537 reproduces the abstract | No ("Raw Data") | 3 | **3** |
| B22 | 10.1038/s41929-024-01199-0 | MATLAB randn seed 0, 32/32 in cols A and B at offsets 72,115 and 216,616 | **Confirmed, to about 1e-9 rather than "exactly".** Agreement is ≤1.5e-9 absolute. Col B includes a wedge rejection that only the correct ziggurat variant reproduces. All 9 columns of Fig.4d-f give 270/270. Fig 2e (26/26) and Fig 1m-o (288 numeric cells; Blacklight says 336) also replay from seed-0 rand, and the Fig 3a-c zero-intensity rows duplicate the Fig 4 values. The headline evidence is therefore not independent | No, and the released MATLAB code has no rand/rng calls | 3 | **3** (scope understated) |
| B24 | 10.1038/s41467-024-55232-8 | R runif seed 42, offsets 5497/5593/5689, 288 values, residual <5e-6; "direct evidence for the headline phosphorylation response" | **Replay confirmed exactly** (96/96 × 3; legend means reproduce). **Claim linkage incorrect.** Fig. 4 is titled "CDH5 **Y685** tyrosine phosphorylation **decreases** with increasing IOP". The abstract's "CDH5 phosphorylation … all increase" refers to pY658 (Fig. 3), which was not replayed. The title claim (FYN/IOP) rests on the Fig. 8 knockout data, whose replay the referee could not land (10/68 hits, chance level) | No | 3 | **2** (3 only if a Fig 8A replay is verified) |
| B27 | 10.1371/journal.pone.0323457 | Seed-42 NumPy normals, 12 groups of 30, offsets 146 and 468, 5.49+1.06z and 8.14+0.42z | **Confirmed exactly** (all 360 values, residual ≤1.4e-14; offsets 146+30k and 468+30k). All 12 fitted (a, b) pairs **equal the Table 2 means ± SD**, while the file's own statistics differ (e.g. 5.586 ± 0.927 vs 5.49 ± 1.06). So Table 2 holds generator parameters | No ("S1 File Raw_Data…") | 3 | **3** |
| B29 | 10.1038/s41467-026-78717-0 | 60,000 cells = seed-42 NumPy normal blocks of 1,000, affine in log time; "workbook discloses a lognormal timing model" | **Replay confirmed exactly** (max log-residual ≤1.07e-14). The generator is t = μ·exp(σz − σ²/2) with CV 6/8/12%. The Fig. 8c speed-up labels (1101×–13050×) are ratios of the generator means, not of the trial averages. **Disclosure is deposit-only and self-contradictory**: "lognormal model, CV≈6-12%" sits beside the same values labelled "Measured" and "independent random seeds". The article and SI present "wall-clock runtime … (1000 trials)" | **Partly, in the deposit only, contradicted in the same file.** The article and SI disclose nothing | 3 | **3** (weakens magnitude, not direction) |
| B30 | 10.1038/s41563-021-01161-6 | Fig 2c 45 grey markers = MATLAB randn seed 42 (vertical); Fig 3b runs; S19 320 markers = rand seed 31 | **S19 confirmed exactly** from the free SI PDF (r = −0.99998957, max residual 0.00267 pt; the caption says "measured every 25 s"). **Fig 2c/3b untestable by legitimate means**: the producer's article source is a third-party reading-group copy of the paywalled article (`[redacted third-party host]`), which the referee did not open. Axis semantics from the publisher captions: the Fig 2c y-axis is the measured W, so randomness there is not plotting jitter. Fig 3b is a jittered strip plot in y, so the producer's use of *horizontal* positions is correct | No | 3 | **2 as legitimately verified (S19 is a supplementary stability control); 3 pending** a Fig 2c/3b replay from a licensed publisher PDF |

**Blacklight summary.** All 9 replays are real. Clean-replay status holds for all 9 (B30 qualifies on S19 alone), so **22/30 stands**. The "B29-style disclosure" test found no Tier 3 call where the paper itself discloses simulation. B29's deposit-only disclosure contradicts itself, so Tier 3 holds there.

Referee Tier 3 count: **6 firm + 1 pending (B30) = 6–7/30** vs 9/30 reported. The downgrades:
- **B14** has independent proteomic, transcriptomic, ELISA and IHC evidence for the headline. This is the same rule the producer applied to B08 (Tier 2).
- **B24** affects a supporting panel with the opposite direction to the abstract's phosphorylation claim.
- **B30** has its primary panels unverifiable without the third-party copy.

### 2b. Psychology Tier 3 (8/8) + Tier U (1/1) re-checked

| Draw | DOI | Focal discrepancy present? | Innocent explanation tested | Primary-claim linkage | Producer tier | Referee tier |
|---:|---|---|---|---|:-:|:-:|
| P03 | 10.15561/20755279.2024.0503 | **Yes, exactly as printed**: −0.092 (0.027)\*\*\* with [−.145, .321]; 0.257 (0.033)\*\*\* with [.002, .130] | Every other Table 2 interval equals β ± 1.96·SE (Wald, despite the "BC" label). −0.145 = −0.092 − 1.96·0.027 exactly, and .321 ≈ the adjacent row's correct upper bound 0.322, which points to a row-copy transcription error. z = −3.41 and 7.79 from estimate/SE, so **significance is unchanged** under any reading | The mediation is the primary analysis, but no direction or significance decision changes | 3 | **2** (borderline 1–2) |
| P05 | 10.3390/bs14040311 | **Yes**: grand mean 3.19 < every profile mean 3.57–4.87 (same 1–5 item-mean scale; the n-weighted profile mean is 4.34). The χ² ≤ 10.56 bound is mathematically correct (SE_diff ≥ \|s₁ − s₂\|) | One consistent relabelling of profiles reproduces **all 54** pairwise χ² within their bounds, and the Table 3 group sizes fit the same relabelling. So the χ² values look like genuine output with **mismatched profile labels**, not impossible statistics | Profile identity, including the abstract's satisfaction ranking, cannot be determined. The omnibus tests stand | 3 | **3 (borderline), for a different reason** than the producer gives |
| P08 | 10.3390/ijerph20021211 | **Yes**: 85/382 vs 52/233, crude OR 0.9962, χ² p = 0.985 | §2.4: sex is the *only* association variable, so the model is unadjusted. 1.795 (1.184–2.722) is reproduced only by a 99/38 female/male split, which contradicts Table 2 | The abstract asserts female risk; direction and significance change | 3 | **3** |
| P09 | 10.1057/s41599-024-04073-3 | **Yes**: Alamer SDT-L2 five-point scale described twice; A/C/R means 5.25–5.90; no other instrument described anywhere; the Discussion ties A/C/R to SDT-L2 | Not a false positive, but the likely cause is a mis-described (probably ≥6-point needs) instrument. Pre-test t-values recompute from the printed means and SDs | The headline outcomes (enjoyment, IL2SS) are correctly scaled. A/C/R are null secondary outcomes. Pre-test autonomy is one predictor in an abstract claim, but **no estimate or decision is shown to change** | 3 | **2** |
| P11 | 10.3390/healthcare11121724 | **Yes, more extensive than stated**: 9 prose/table sign flips (guilt and shame), "Of the 16 correlations, 18…" | Reverse-scored guilt (shame–guilt r = −0.496) would rescue abuse→guilt but invert rejection→guilt (also "confirmed" in the abstract). H3/H4 swap the High/Low N labels | The abstract and conclusions state the guilt direction, which no single coding makes consistent | 3 | **3** |
| P19 | 10.3390/ijerph20021453 | **Yes**: the awareness row's sex cells 9 and 12 (sum 21) duplicate the Table 3 "taught about mental health: Yes" row, percentages included. All 22 other Table 5 rows sum correctly. Headers Male n(52)/Female n(41) are swapped vs the text | Copy-paste signature | The abstract's "About 50%" = 46/93 = 49.5%, the printed total, also repeated in the Results prose. No sex-specific claim depends on the cells | **U** | **1** |
| P20 | 10.1017/s1368980024001381 | **Yes**: abstract "More than half of the videos portrayed 'body checking'"; Discussion "(57 %)"; Table 1 47/250 = 18.8%; 47/83 = 56.6% | The very next abstract sentence uses an explicit body-image subset, and the body-checking sentence does not. No text gives 83 as the denominator. Not a false positive | Lead abstract result | 3 | **3** |
| P26 | 10.7759/cureus.74113 | **Yes**: r = +0.624 means "also the stress levels" (Results, Limitations) but "stress management" and "reduces stress" (Abstract, Discussion, Conclusions) | The instrument is the PSS-10 (higher = more stress) with no rescoring reported. The positive stress–resilience r = 0.457 hints at a coding problem only the data can resolve | Title and abstract headline | 3 | **3** |
| P27 | 10.3389/fpubh.2023.1012337 | **Yes**: higher score = more loneliness (Methods). Table 4 −1.05/−1.53, SEM −0.96/−1.42, Table 5 indirect estimates all negative; the abstract says "positive effect" | The Table 5 direct and total columns are unsigned magnitudes (0.214 + 0.098 = 0.312), a likely source of the misstatement. The Results (Table 4, SEM) and Discussion ¶2 state the correct negative direction | The abstract misstates the direction of the paper's own estimates for a headline exposure | 3 | **3** |

**Psychology summary.** The focal discrepancy is present in **9/9**: 0 false positives, and no erratum or correction is on Crossref for any of them.

Referee Tier 3 count: **6/30** vs 8/30 reported (P03 and P09 → Tier 2; P05 retained only with a rewritten rationale). P19 moves U → 1. Referee tier distribution: **Tier 1 10, Tier 2 14, Tier 3 6, Tier U 0**.

### 2c. Effect on reported numbers

| Quantity | Reported | Referee-adjusted |
|---|---|---|
| BL Tier 3 | 9/30, 30.00% (16.66%–47.88%) | **6/30, 20.00% (9.51%–37.31%)**; 7/30 = 23.33% (11.79%–40.93%) if B30's Fig 2c/3b replay is confirmed from the publisher PDF |
| BL Tier 2 | 12/30 | 15/30 (14/30 if B30 is confirmed at Tier 3) |
| Psych Tier 3 | 8/30, 26.67% (14.18%–44.45%) | **6/30, 20.00% (9.51%–37.31%)** |
| Psych Tier 1 / 2 / U | 9 / 12 / 1 | 10 / 14 / 0 |
| Cohort share, Tier 3 via flagged stratum | **7.95% (4.23%–13.25%)**, 79.5 papers | **5.96% (2.83%–11.12%)**, 59.6 papers (28.3–111.2) |
| "Tier U also Tier 3" scenario | 8.94% | Moot once P19 is Tier 1; replace with a sensitivity band: 6–8 Tier 3 → 5.96%–7.95% |

Inter-rater note: the referee disagreed with the producer on **7 of 18** tier calls in this targeted Tier 3/U subset (B14, B24, B30, P03, P09, P19, plus P05's rationale). Every move went *down* or toward a more specific call. That supports the report's own limitation ("single adjudicator") and means the Tier 3 counts are adjudicator-sensitive.

---

## 3. Framing, tone and methodological caveats

**Tone.** Collegial and constructive throughout. A scan for loaded terms (fabricat*, fraud, fake, sloppy, misconduct, manipulat*, suspicious) found none. The "Constructive takeaways" section is a model of routing-oriented language. Keep it.

**Framing, done well.**
- The projection is correctly labelled as the *flagged-stratum contribution* and not an all-cohort prevalence.
- The audit yield vs. sensitivity distinction is explicit.
- Blacklight's own selection statement ("no statement … that they were simulated") is usefully qualified by B17, B28 and B29.

**Caveats to add or fix**
1. **"Unflagged stratum" is a misnomer.** The ledger meta reports `phase1_unique_papers_flagged = 533` and `defense_disproved_count = 4`. So the 702 papers outside the ledger include about 235 that the screen *did* flag at phase 1 but did not confirm. Call them "papers without a confirmed ledger finding" and note that they are heterogeneous. This strengthens the existing point that their Tier 3 contribution is unidentified.
2. **Bold headline projection** (line 7): update it to the adjusted figure, or present it as a range across adjudicators (5.96%–7.95%) with both Wilson bands. The Tier 3 count is the most judgment-sensitive number in the report and should not be the only bolded figure.
3. **Cohort description**: the source page says the 1,000 are the most-cited OA psychology papers 2023–2025, *plus 16 retained Frontiers papers from an earlier 100-paper run*. "High-citation, open-access cohort" is fine; optionally add the 16-paper detail.
4. **Attribution**: the source page credits "Plausible Deniability Labs, Research/009, Dr. Josh C. Simmons". "Josh C. Simmons's Research/009" is accurate. Optionally name the lab.
5. **Source legitimacy (B30)**: the report's own rule is public reading. The B30 article link and the `local_source_hashes` entry point to a third-party copy of a paywalled Nature Materials article. That must not appear in a public-facing document, and the evidence derived from it must be marked accordingly (R1).
6. **Finite-population**: disclosed. The binomial Wilson is conservative relative to FPC or hypergeometric bounds (§1). One sentence would close the question (O3).

---

## 4. Required edits (mandatory for ACCEPT)

**R1. B30, source and tier.**
- Replace the `article` link `[redacted third-party PDF URL]` with `https://doi.org/10.1038/s41563-021-01161-6`, in both the MD and `summary.json` (`article_url` and `local_source_hashes`).
- Either (a) redo the Fig 2c/3b vector replay from a licensed publisher PDF and keep Tier 3, or (b) set the tier to **2**: "S19 (supplementary stability control) verified from the free SI; Fig 2c/3b replay pending a licensed copy".
- Name the Fig 2c subpanel that holds the 45 grey markers. Note that Fig 3b is a jittered strip plot (horizontal = W).

**R2. B24, claim linkage and tier.** Replace "This is direct evidence for the headline phosphorylation response" with:

> "Fig. 4B (pY685, which the paper reports as decreasing with IOP) is a supporting phospho-regulation panel; the abstract's 'CDH5 phosphorylation … increase' rests on pY658 (Fig. 3) and the FYN/IOP headline on the Fig. 8 knockout data, neither of which was replayed."

Set the tier to **2**, unless a Fig 8A replay is verified.

**R3. B14, scope and tier.**
- Replace "Several 15-row western-blot condition blocks replay…" with "All 180/180 Part B values replay as one contiguous seed-42 NumPy normal stream (offsets 0–179), with generator parameters equal to the printed Part A mean ± SD".
- Replace "The paper cites these tissue comparisons for headline protein upregulation" with "These are presented as western-blot validation of the omics-based S100A11 upregulation; the headline also rests on proteomic, transcriptomic, ELISA and IHC evidence that this flag does not touch".
- Set the tier to **2**, which is consistent with the B08 rule.

**R4. P03, tier and mechanism.** Add:

> "Every other Table 2 interval equals β ± 1.96·SE; the amotivation lower bound equals −0.092 − 1.96·0.027 exactly and .321 matches the adjacent row's upper bound (0.322), consistent with a row-copy transcription error. Estimate/SE give z = −3.41 and 7.79, so neither significance decision changes."

Set the tier to **2**.

**R5. P09, tier.** Replace "The measurement conflict affects the interpretation of the article's primary motivation outcome" with:

> "Autonomy, competence and relatedness scores have no documented instrument; they are null secondary outcomes. Pre-test autonomy enters one abstract-level predictor, but no estimate or significance decision is shown to change."

Set the tier to **2**.

**R6. P05, rationale.** Replace the χ²-bound sentence and "Distinct estimands could explain…" with:

> "The grand mean (3.19) and the profile means (3.57–4.87) use the same 1–5 item-mean scale, so the grand mean cannot lie below every profile mean. All 54 pairwise χ² values agree with the printed means and SEs under one consistent relabelling of profiles that the group sizes also support but the footnote and §3.4 contradict, so profile identity, including the abstract's satisfaction ranking, cannot be determined from the paper."

Tier 3 is retained as borderline.

**R7. P19, tier.** Replace "cannot determine which values support the abstract's roughly 50% awareness result" with:

> "The abstract's ~50% equals the printed total (46/93 = 49.5%), repeated in the Results prose; the sex cells duplicate Table 3, so only the subgroup breakdown is lost."

Set the tier to **1**.

**R8. Recompute every dependent number** after R1–R7:
- Header lines 5 and 7.
- The tier table: BL 3/15/6/6 (or 3/14/7/6 with B30 confirmed); Psych 10/14/6/0.
- The projection table and line 68.
- The "Tier U also Tier 3" scenario: drop it, or replace it with an adjudicator-range row (6/30–8/30 → 5.96%–7.95%).
- `summary.json` `tiers`, `tier3_projection`, and the per-paper `tier` fields.

**R9. "Unflagged" wording.** On lines 7, 61 and 68 and in `summary.json` `scope.limitations`, say "papers without a confirmed ledger finding (702, including ~235 phase-1-flagged but unconfirmed)".

**R10. Factual corrections to evidence cells.**
- **B09**: replace "offset 79 … (195/266 across both groups)" with "195/202 Group2 Pre-LDL values (draws 143–344) and 196/202 Group2 Post-LDL values (draws 707–908), plus 48/64 and 56/64 Group1 values". Optionally add: "Mann–Whitney p on the stream-only values is 0.89 and 0.23 versus the reported 0.049 and 0.027."
- **B11**: replace "Neighboring technique files also align to the same stream" with "At least 14 of 48 files are exactly feasible under one affine map of the same stream at 30-aligned offsets; Tables 6 and 8 reproduce exactly from the files, and no simulation is disclosed."
- **B22**: "exactly reproduces 32/32" → "reproduces 32/32 (≤1.5e-9 absolute)". Add: "Fig 1m-o, Fig 2e and the Fig 3a-c zero-intensity rows also replay, so the headline evidence is not independent."
- **B29**: replace "The workbook discloses a lognormal timing model" with "Only the deposit mentions a lognormal timing-noise model, and the same sheets label the values 'Measured'; the article and SI present wall-clock runtimes over 1000 trials. The Fig. 8c speed-up labels are ratios of the generator means." Also update line 57 ("B29 discloses a lognormal timing model in its deposit") to the same effect.
- **P27**: replace "The abstract and Results give a positive direction" with "The abstract, one Results sentence under Table 5 and Discussion ¶1 give a positive direction, while the Table 4/SEM Results text and Discussion ¶2 correctly give a negative one". Replace "The direction … changes" with "The abstract misstates the direction found by the paper's own estimates".
- **P1** (Tier 2, outside the mandated set; internal logic): "Even the normal-limit one-sided p is about 0.0287" reads as support for non-significance, but 0.0287 < 0.05. Rephrase: "Only an unstated one-sided test (p ≈ 0.029) would support the significance claim."

## 5. Optional edits

- **O1.** Reconcile `sampling_python` (3.15.2) with `analysis_runtime.Python` (3.14.9) in `summary.json`.
- **O2.** P11: add the H3/H4 group-label inversion and the reverse-coding analysis (no single coding makes both confirmed guilt hypotheses consistent). P26: note that the PSS-10 is a stress scale with no reported rescoring. B27: note that the Table 2 means ± SD equal the generator parameters.
- **O3.** After the Wilson disclosure, add one sentence: "With the finite-population correction (N = 298) the Tier 3 interval narrows slightly (e.g. 4.37%–12.97% for 8/30), so the binomial interval is conservative."
- **O4.** Add a note on Blacklight count discrepancies observed during replay:
  - B20: Sof-Lex not reproduced, so Blacklight's 180 values cannot be confirmed (120 + a near-replay control).
  - B09: "71 further" not reproduced (104 Group1 matches).
  - B22: Fig 1m-o has 288 numeric cells versus Blacklight's 336.
  - B11: 39/48 not reproduced under a single affine map.

  This would be useful constructive feedback to the screen.
- **O5.** In "Constructive takeaways", recommend independent second adjudication of *every* Tier 3 call, not only borderline ones, given the 7/18 disagreement rate here.

---

## 6. Reproducibility of this referee pass

- **Frames**: re-downloaded 2026-12-16 into fresh directories. Hashes match (§1).
- **Sampling**: CPython 3.15.2, `random.Random(20261217).sample(range(N), 30)`.
- **Statistics**: Wilson computed from first principles. Hypergeometric and Clopper–Pearson via SciPy for comparison.
- **Spot-check sources**: PMC OA JATS XML and supplements, publisher-free ESM files (static-content.springer.com, journals.plos.org), the PeerJ deposit, OA journal PDFs (sportedu.org.ua, nature.com OA), Crossref for correction notices. All data-file SHA-256 values matched the producer's recorded hashes.
- **Not opened**: the third-party B30 copy, and Zenodo 10.5281/zenodo.21482874 (rate-limited, HTTP 403).
- **Unavailable**: Europe PMC search (503), so a correction search there was not possible. Crossref showed no update/correction relation for any of the 18 DOIs checked.
- **MATLAB randn**: independent ziggurat implementation validated against MathWorks-documented seeds 0–3. Not validated for seed 42 (no published reference output), which matters only for B30's Fig 2c, not tested here.
- **Scope limits**: Tier 1/2 papers and the 6 Blacklight Tier U / unresolved papers were outside this re-check (except P1's wording). The referee's tier calls are themselves single-rater judgments made with knowledge of the producer's calls.

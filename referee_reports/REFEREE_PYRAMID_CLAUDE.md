# Blind referee report: Conclusion-Impact Pyramid and Audit Science / RNG audit

**Referee:** Claude (independent, adversarial). **Date:** 16–17 December 2026 (US Eastern).
**Targets:** `rct_conclusion_impact_codex/RCT_CONCLUSION_IMPACT_REPORT.md` (+ `summary.json`, private per-paper map) and `nuanced_meta_audit_codex/NUANCED_AUDIT_AUDITSC_RNG.md`.
**Privacy:** this file contains no DOI, title, PMCID, author or validation ID from the private clinical-trials cohort. Cohort cases are referred to by referee blind IDs (B01–B16), and the key is in `private/blind_key.json`. Audit Science finding IDs and the named RNG papers are public and appear below.

## Bottom line

| # | Headline number | Verdict | Use instead |
|---|---|---|---|
| 1 | 92 validated TRUE flags among 118 retained sampled flags; 4,175/15,363 flag rate | **ACCEPT** | — |
| 2 | Tier split 68 / 20 / 3 / 1 | **ACCEPT_WITH_EDITS** | **68 / 21 / 2 / 1**: one Tier 3 call fails Codex's own rubric (see 1.2) |
| 3 | Tier 3 projected prevalence **0.69% (Wilson 0.24%–1.96%)** | **ACCEPT_WITH_EDITS** | **0.46% (fixed-frame Wilson 0.13%–1.62%; Clopper–Pearson 0.06%–1.63%)**, about 71 papers (range 20–250) of the 15,363. If the single adjudicator's call is kept, 0.69% is arithmetically exact, so present it as "0.5%–0.7% depending on one disputed call" |
| 4 | "2 of the 3 Tier 3 cases are p = 0.05 flips" | **ACCEPT_WITH_EDITS** | Both flips are real, but neither is caused by the sampled arithmetic error. In both papers the flagged cell's own error is a ≤0.1-point rounding slip; the flip comes from the reported p-value in the same row disagreeing with that row's printed counts. One flip is on a secondary outcome that the conclusions cite; the other is on one of several primary outcomes, with the others intact |
| 5 | "1 Tier 3 case affected a primary-endpoint measurement" | **REJECT** | The paper's primary analysis (difference 9, 95% CI −34 to 52; average change 30) reproduces exactly from the correct counts. The decision is recoverable and unchanged, so the case is Tier 2 |
| 6 | Tier 1 **15.66%**, Tier 2 **4.61%**, Tier U **0.23%**; sum **21.19%** | **ACCEPT** (arithmetic) | With the reclassification, Tier 2 = **4.84% (3.25%–6.98%)**. Tier 1 and Tier U are unchanged |
| 7 | Bootstrap 95% CIs | **ACCEPT_WITH_EDITS** | They reproduce to every printed digit (same seed). Do **not** quote the Tier 3 or Tier U bootstrap intervals: the 0.00% lower bound is an artefact, because 4.8% of resamples contain no Tier 3 case. Use Wilson or Clopper–Pearson for the rare tiers |
| 8 | Sampled Tier 1/2 papers under-graded? | **ACCEPT** (none found) | 12/12 blind agreement, which bounds the under-grading rate at 0%–24% (Wilson) |
| 9 | C1 263/2,733 (9.62%); C4 69/2,696 (2.56%) decision-error flags | **ACCEPT** | These are raw flag rates; C4 is descriptive only |
| 10 | Audit Science page 1: **20/20 real** | **ACCEPT_WITH_EDITS** | 10/10 of my spot-checks reproduced. Date the frame: "first 20 at the 16 Dec evening snapshot". The live list has since drifted (total 236 → 239–240; new finding 4870 at rank 1 pushes 3855 to overall rank 21) |
| 11 | Audit Science tiers **1 / 11 / 8** (8/20 = 40% Tier 3) | **ACCEPT_WITH_EDITS** | 8/10 of my tiers matched. My two disagreements go 4051 T1 → T2 and 3944 T2 → T3 (borderline), giving **0 / 11 / 9**. Quote **"8–9 of 20 (about 40–45%)"** and drop "1 was cosmetic" |
| 12 | Baker 10° block **150/150** | **ACCEPT** | Independently reproduced, bit-exact |
| 13 | "Removing the 150 RNG values preserves the direction of the size–angle relationship" | **ACCEPT_WITH_EDITS** | True, and stronger than stated: it holds after removing all three RNG blocks (450 values). But it is a weak test, and the per-angle sizes and n were wrong (see 2.3). Replace "independently replicated block" with "RNG-reproduced block" |
| 14 | Metascience Observatory **4,677/6,484 (72.13%)** dismissed by AI | **ACCEPT_WITH_EDITS** | Every number is exact. Call it an *AI-triage dismissal share*, not a false-positive rate. None of the 4,677 dismissals was human-checked. The 9-paper human review is 5 from an earlier pilot plus only 4 from the AI stream; Codex's text misses this |

---

## Target 1: Clinical-trials Conclusion-Impact Pyramid

### 1.1 Method (blind phase)

1. I built tier-free packets (`scripts/make_packets.py`, `scripts/full_text.py`) from the frozen JATS XML (zstd cache) for all 3 Tier 3 cases, the 1 Tier U case and 12 Tier 1/2 cases drawn at random (seed 20261216). The order was shuffled so the grader could not tell which was which. Each packet held the sampled cell, the locator, the table grid, the abstract and the full text. Codex's tier labels and adjudication text were stripped.
2. Two independent graders received only the packets and the rubric definitions, copied verbatim from Codex's report. They recomputed k/N and identified each row's role. For outcome rows they re-ran the stated test (scipy) on the printed counts.
3. Only after both batches came back did I unblind against Codex's per-paper map. I then re-ran the single disputed case myself (`scripts/b09_ancova.py`).

### 1.2 Results: the 16 blind cases

| Codex tier | n | Blind tier agrees | Disagreements |
|---|---:|---:|---|
| Tier 3 | 3 | 2 | **B09: Codex T3, blind T2** |
| Tier U | 1 | 1 | — (the grader adds that the cell may not be an error at all; see 1.4) |
| Tier 1 / Tier 2 (random 12) | 12 | 12 | none; no under-grading |
| **Total** | 16 | **15/16** | |

**Tier 3 cases:**

- **B04: Tier 3 holds, with a caveat.** The stated Fisher test on the printed 2×2 counts gives p ≈ 0.77 (0.768 for Codex; 0.77 for the blind grader, also under the alternative denominator). The paper reports p = 0.035. The endpoint is a named secondary outcome, but the abstract and conclusions claim a benefit on it, so it meets the rubric's "reproducible threshold conflict / change in the main conclusion" clause. Caveat: the sampled C2 discrepancy itself is a last-digit rounding slip. The Tier 3 status comes from the row's p-value, not from the flagged arithmetic.
- **B16: Tier 3 holds, with a caveat.** The outcome is in the paper's stated primary outcome set. Pearson χ² on the printed counts gives p = 0.053 (0.069 with continuity correction) against a reported 0.041. As a check on the method, the same recomputation reproduces the table's two baseline p-values exactly, and a second primary-set row also flips (0.054 vs reported 0.048). The caveats are the same: the sampled cell's own error is a 0.1-point truncation, and other primary outcomes (p = 0.0002) still carry the main conclusion. Tier 3 is defensible under the rubric's threshold clause. It is **not** a case of "the arithmetic error flipped the result".
- **B09: Tier 3 fails, reclassify to Tier 2.** The flagged cell is one cluster's displayed value of the primary implementation outcome. It prints 86% where the counts give 98.2%; the printed figure is the baseline-to-post *change* (85.96) typed into the percentage column. Codex's adjudication says the published adjusted between-group decision "cannot be independently reconstructed". It can:

  | Input | Intervention mean change | Adjusted difference (95% CI), p |
  |---|---:|---|
  | Correct counts (54/55) | 30.21 | **9.02 (−33.6 to 51.6), p = 0.653** |
  | Printed 86% | 28.47 | 6.98 (−34.1 to 48.0), p = 0.717 |
  | Paper reports | **30** (2 to 59) | **9 (−34 to 52)** |

  The paper's own analysis used the correct counts, and its null conclusion is unchanged. The error is display-only, plus a knock-on range in the Discussion. Codex's rubric reserves Tier 3 for primary-endpoint errors "whose effect on the overall inferential decision cannot be recovered", so by that rubric this case is Tier 2.

**Random Tier 1/2 sample (12):** every blind tier matched. The closest call to an under-grade was B13, which Codex and the blind grader both put in Tier 2. There, an exploratory post-hoc success-vs-failure comparison reports p = 0.008 on whole-arm counts; consistent counts give p ≈ 0.125. That conflicts with the threshold, but on a post-hoc, never-cited secondary analysis, so Tier 2 is correct under the rubric. With 0/12 under-grades, the 95% Wilson upper bound on the under-grading rate is 24%, so the remaining 76 unsampled Tier 1/2 calls are not certified.

### 1.3 Statistical recomputation (`scripts/recompute.py`, `scripts/revised.py`)

**Inputs:**
- `private/validation/scored.jsonl`: group A has 120 rows, 118 still flagged. Their classes are TRUE 92, CONVENTION 15, EXTRACTION 9, UNCLEAR 2, matching Codex.
- `results/aggregate.json` (headline): 4,175/15,363 = 27.175682%.
- SHA-256 hashes match the values Codex recorded for both the local validation files and the published JSON files.

**Results:** all of Codex's figures reproduce exactly.

| Tier | Codex count | Projection | Fixed-frame Wilson | Bootstrap (100k, seed 20261216) |
|---|---:|---:|---:|---:|
| T1 | 68 | 15.6606% ✓ | 13.21–17.98% ✓ | 13.20–18.09% ✓ |
| T2 | 20 | 4.6060% ✓ | 3.06–6.72% ✓ | 2.81–6.51% ✓ |
| T3 | 3 | 0.6909% ✓ | 0.24–1.96% ✓ | 0.00–1.60% ✓ |
| TU | 1 | 0.2303% ✓ | 0.04–1.26% ✓ | 0.00–0.70% ✓ |

Further checks, all matching Codex: the 120-draw T3 projection is 0.6794%, the T3+TU sensitivity is 0.9212%, and the sum is 21.188%.

**Referee-adjusted counts (68 / 21 / 2 / 1):**

| Tier | Share of 92 | Projection | Fixed-frame Wilson | Clopper–Pearson | Bootstrap |
|---|---:|---:|---:|---:|---:|
| T2 (21) | 22.83% | **4.84%** | 3.25–6.98% | — | 3.01–6.77% |
| T3 (2) | 2.17% (0.60–7.58%) | **0.46%** | **0.13–1.62%** | 0.06–1.63% | 0.00–1.16% (do not quote) |

**Notes for tightening:**
- **Fragile point estimate.** Each Tier 3 case moves the projection by 0.23 percentage points. With n = 2–3 events, any tweet should give the interval, not just the point.
- **Bootstrap lower bound.** P(zero Tier 3 cases in a resample) = 4.8% > 2.5%, so the percentile lower bound is pinned at 0. Codex discloses this, but the bootstrap column should not reach a headline.
- **Unit.** The unit is one sampled flag per flagged paper, so the Tier 3 rate is *neither* the share of papers with any conclusion-affecting error nor a per-trial rate. Codex states this correctly; keep that sentence next to any number.
- **Single adjudicator.** Impact tiers came from one reviewer, and my blind pass disagreed on 1 of 4 high-stakes calls (T3/U), against 0 of 12 on the T1/T2 boundary. Adjudication error is not in any CI.

### 1.4 Other observations

- **Tier U case (B06).** The blind grader agrees it is unassessable but argues the cell may not be an error at all: under the table's own arm denominator (15), 2/15 = 13.3% is correct, and the pipeline appears to have applied a header from a different block. If this is confirmed, overall precision falls from 92 to 91 TRUE. That is minor, but worth a note to the validation lane.
- **Headline-sentence edit.** "In two of the three Tier 3 papers, the stated tests applied to the printed counts changed the reported significance decision" should become "two of the sampled flags sat in a row whose reported p-value is inconsistent at p = 0.05 with that row's printed counts". The current wording implies that the percentage discrepancy caused the flip.

---

## Target 2: Audit Science, Blacklight and the Metascience Observatory

### 2.1 Audit Science page 1: 10 of 20 spot-checked

**Spot-check set.** I chose 10 of Codex's 20 findings to over-weight Codex's Tier 3 calls: 6 of the 8 Tier 3, the only Tier 1, and 3 Tier 2s. Each was re-derived from the publisher's PMC Open Access S3 deposit; the downloaded files' hashes matched Codex's stored ones. Detailed notes are in `private/target2/audit{A,B}/`.

**Snapshot drift.** Live page 1 on 16–17 Dec gives total 239–240 against Codex's 236. A new finding, 4870, is now rank 1, so 3855 has dropped to overall rank 21 (page 2). The remaining 19 of Codex's 20 are still on page 1, in the same relative order.

| Finding | Codex tier | Core discrepancy (referee) | Referee tier | Agree? |
|---|:-:|---|:-:|:-:|
| 3853 | 2 | CONFIRMED: symmetric triplets 34/36, 31/32, 104/108, plus two further sheets at 7/7 and 16/16 | 2 | ✓ |
| 1347 | 3 | CONFIRMED: ACC column is a live `=F/3` of CA1; identical t = 2.6127, p = .017389 | 3 (medium) | ✓ |
| 4042 | 3 | CONFIRMED: RandomState(50) r = .90763 / .91606; R² .991/.992 with the seed term, .13/.19 without | 3 | ✓ |
| 4725 | 3 | CONFIRMED: bare − coated = 7.1 °C at 5,321/5,321 rows; spectra are also fixed offsets | 3 (high) | ✓ |
| 4130 | 3 | CONFIRMED: Fig. 5c 100 values; 55 distinct values recur in Figs 1d/4e, including control values labelled as treated | 3 (medium) | ✓ |
| 3363 | 2 | CONFIRMED: 12/12 exact midpoints | 2 | ✓ |
| 4051 | **1** | CONFIRMED: EPA field ≡ ITA field (SIFT/RANSAC, 398 inliers) | **2** | ✗ (one tier up) |
| 3944 | **2** | CONFIRMED: Random(42).uniform(23.7, 25.5) 99/99 to 5 d.p.; V/W headers swapped | **3** (medium, borderline) | ✗ (one tier up) |
| 4616 | 3 | CONFIRMED: 48 `RAND()` formulas plus 145 neighbour means = 193/256 generated | 3 | ✓ |
| 3855 | 3 | CONFIRMED: seed 5489, 394/394 cells in 33 columns | 3 (high) | ✓ |

**Verdict:**
- **Core discrepancies: 10/10 confirmed.** Codex's 20/20 is credible.
- **Tiers: 8/10 agree.** Both disagreements are *upward*, so Codex did not over-grade Tier 3.
  - 4051: I read the micrograph as standing in for a stated experimental condition, with corroboration elsewhere, so Secondary rather than Cosmetic.
  - 3944: the 100-cycle durability trace is the paper's only stability evidence. It is borderline, though, since the central result is independent.
- **Weakest Tier 3s on Codex's side:** 1347 and 4130 (medium confidence). Both have independent lines of evidence for the broader claim. Codex's own sensitivity analysis (6–9 Tier 3) already spans this.

**Recommended number:** "8–9 of the first 20 (about 40–45%) affected a primary claim on our rubric; 20/20 discrepancies were real." Keep Codex's caveats that this is a top-ranked, pre-screened convenience sample and not a precision estimate for the 4,046 launch figure.

### 2.2 Baker *Nature* Fig. 2d: the 10° block (`scripts/baker_check.py`, plus the agent's `private/target2/baker_mso/scripts/`)

**150/150: confirmed.** The values in `Fig2d_cone-angle_size` E169:E318 equal `round(RandomState(42).normal(132.454545, 13.329978, 150))`, where the mean and SD are the sample mean and sample SD (ddof = 1) of E147:E168. My own script reproduces 150/150. Population SD gives 117/150, and no other seed from 0 to 999 exceeds 90.

**Blacklight's 441/450 is also reproducible, which Codex did not do.** The 13° block (D328:D477) and the 8° block (F109:F258) match the same seed-42 stream with a multiplicative jitter from draws 151–300 (fitted parameters). That gives 146/150 and 145/150, and all nine misses are 1–12 nm higher.

**"Direction preserved": true but weak.** Per-angle medians in nm, with n in brackets:

| Subset | 40° | 20° | 13° | 10° | 8° | Spearman ρ |
|---|---|---|---|---|---|---|
| As published | 38.7 (254) | 69.7 (272) | 98.6 (476) | 138.2 (317) | 190.0 (270) | −0.956 |
| Minus the 10° block only (Codex's test) | 38.7 | 69.7 | 98.6 | **148.5 (167)** | 190.0 | −0.956 |
| Minus all 3 RNG blocks | 38.7 | 69.7 | 100.1 (326) | 148.5 (167) | 189.5 (120) | −0.954 |
| IPD manual remeasurement (digitised, ±1 nm) | ≈40 | ≈77 | ≈90 | **≈127** | ≈184 | monotone |

The ordering survives every subset, and the remeasurement agrees, so Codex's claim holds. Codex's version understates the problem, though:
- **Codex's test excluded only one block.** RNG blocks make up 31.5% of the 13° column, 47.3% of 10° and 55.6% of 8°.
- **The test is weak.** Each RNG block was parameterised from its own angle's genuine data, so excluding it could hardly reverse the order. The clean 40° and 20° columns carry most of the slope.
- **The published magnitudes and n were wrong.** The 10° median was about 10 nm low against the cleaned workbook, and the plotted n was inflated (317 shown against 167 real at 10°; 270 against 120 at 8°).
- **The cleaned workbook is not a reliable size estimate either.** Its 10° median (148.5) is about 21 nm above IPD's remeasured median (≈127).
- **Wording.** "Independently replicated block" should read "RNG-reproduced block". Nothing was replicated.

**Accurate framing:** the size–angle *ordering* survives removal of all RNG-generated values and is confirmed by the lab's remeasurement; the published per-angle sizes and sample counts do not survive.

### 2.3 Metascience Observatory: 4,677/6,484

The rendered page loads no separate data endpoint. Every figure checks:
- **Funnel totals:** 246,133 scanned = 146,920 no hit + 49,056 suspicious + 31,628 highly suspicious + 15,912 with no numeric data + 2,617 unreadable.
- **AI stage:** 6,484 screened by AI = 4,677 "AI: false positive" + 248 unclear + 1,559 worth investigating (420 high priority).
- **Rate:** 4,677/6,484 = **72.131%**, matching Codex's 72.13%.

**Denominator and framing issues Codex should fix:**
- **What the 6,484 are.** The unit is papers. They are a non-random 8% of the 80,684 flagged papers: 6,079 from the highly-suspicious tier (about 19% of it), 401 from the suspicious tier and 4 from no-hit papers. A further 74,204 flagged papers are unscreened.
- **No dismissals checked.** None of the 4,677 AI dismissals has been human-checked. The 72% is therefore the AI triage's dismissal share, not a measured detector false-positive rate.
- **Human review.** The 9 reviewed papers are **5 from an earlier 2,000-paper pilot** (3 issues, 2 minor) and **only 4 from the AI-escalated stream** (3 issues, 1 not an issue). Codex's "Human review covered nine papers, with six issues, two minor issues and one dismissed" is correct as a total but implies all nine validate the AI stream. Edit it.
- **Draft X reply 3** says "4,677 of 6,484 copy-paste hits". These are papers, so it should read "papers the AI screened".
- **Don't mix detectors.** The same page's RNG detector reports different counts. Keep this number attached to the copy-paste screen only, as Codex does.

### 2.4 Other Target 2 items

- **Codex's draft X reply 1** says "rated 8 as affecting a primary claim". Change it to "8 (9 on a second read)" or "about 40%".
- **Codex's draft X reply 2** is accurate. Optionally add that the 13° and 8° blocks also reproduce, at 441/450.
- These are Codex's drafts. Anything that goes out under Ricardo's name still needs the ricardo-voice pass and the X lint. This report only certifies the numbers.

---

## Files

**Public-safe (this directory):**
- `REFEREE_PYRAMID_CLAUDE.md`
- `scripts/recompute.py`, `revised.py`, `b09_ancova.py`, `baker_check.py`, `make_packets.py`, `full_text.py`

**Private:**
- `private/blind_key.json`: blind ID → validation ID
- `private/packets/`: per-case packets with identifiers
- `private/blind_grades/`: the graders' per-case reasoning
- `private/target2/{auditA,auditB,baker_mso,order}/`: downloads, scripts and notes

**Caveat on the scripts:** `make_packets.py` and `full_text.py` read the private cohort but print no identifiers.

**Not done:**
- I did not digitise IPD's 1.93 GB micrograph archive.
- I spot-checked 10, not all 20, Audit Science rows.
- I re-adjudicated only the 16 sampled RCT cases, not all 92.

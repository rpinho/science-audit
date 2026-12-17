# Conclusion-impact rubric (frozen before any rating)

Version: `conclusion_impact_rubric_v1.0`. Its SHA-256 is recorded in `FREEZE_MANIFEST.json` before any rater sees a dossier. It is not edited after that point. Any later deviation is logged in `results/summary.json` under `deviations`.

## Unit and scope

- **Unit.** One paper: an Arm B audited article whose adjudicated E2 verdict is `CONFIRMED_DISCREPANCY`.
- **What is rated.** Only that paper's in-scope items whose final adjudicated verdict is CONFIRMED. These are the items listed in its dossier.
  - UNRESOLVED items are not rated.
  - E3 incidental findings stay quarantined, as in the KPI.
- **Settled question.** Whether each item is a real discrepancy was already decided by the Arm B audit and is not re-litigated here.
- **The question for the rater:** *given that this discrepancy is real, how far up the paper's chain of inference does it reach?*

## Definitions

- **Primary result.**
  - The result for the outcome the paper calls primary (or main / co-primary).
  - If no outcome is called primary: the result named first in the abstract's results, or the one the abstract's conclusion rests on.
  - For a meta-analysis: the main pooled estimate.
  - For a diagnostic-accuracy or prediction paper: its main accuracy or performance figure.
  - For a non-research item (essay, analysis, feature): the central quantitative claim of its summary or key messages, if any.
- **Headline result.** Any numerical result printed in the abstract's results or conclusions, or in the key messages / "what this study adds" box, if present.
- **Outcome result.** Any estimate, interval, test, p value, event count or rate that compares groups, or that measures an outcome or exposure–outcome association. Adverse-event and harms results are outcome results.
- **Baseline / descriptive number.**
  - Sample or cohort characteristics (Table 1 style).
  - Participant flow and recruitment counts.
  - Follow-up time.
  - Descriptions of included studies.
  - Any number that does not enter an outcome result.
- **Cosmetic.** The printed value is wrong as displayed, but the paper itself makes the intended value unambiguous, so a careful reader would not be misled about any result. Examples:
  - interval bounds printed in descending order where swapping them gives a coherent interval around the estimate (`order_only`);
  - a dropped minus sign where the direction is stated elsewhere in the paper;
  - a percentage that misses k/N by ≤ 2 pp, where the reader can see k and N;
  - a cross-reference or label slip.
- **Plausible resolution.** A way of making the conflicting printed values consistent by deciding which one is right. Examples: the table value is right and the text is wrong, or the reverse; k is right and the % is wrong, or the reverse.

## Tiers (for each item, then for the paper)

**`TIER_3_PRIMARY_CONCLUSION_OR_DIRECTION_AFFECTED`**: a non-cosmetic item that meets **(3a)** or **(3b)**:
- **(3a) Direction, significance or conclusion.** Under at least one plausible resolution, one of these would change for the primary result, or for any headline result the abstract's conclusion relies on:
  - the direction of the effect;
  - its statistical-significance status (interval vs the null value, or p vs the stated threshold);
  - a ranking or comparison the conclusion states;
  - the qualitative conclusion itself.

  Also 3a: the paper's prose states a direction, significance or ranking for such a result that its own numbers contradict.
- **(3b) Headline magnitude.** The item sits in the primary result or a headline result (estimate, interval bound, event count, rate or %), and the conflicting printed values differ by ≥ 10 % relative or ≥ 2 percentage points. Direction and significance are unchanged, and it is not cosmetic.

**`TIER_2_SECONDARY_RESULT_AFFECTED`**: a non-cosmetic item that changes an outcome result but does not meet Tier 3. Examples:
- secondary outcomes;
- subgroup, sensitivity or per-protocol analyses;
- harms tables;
- model covariates;
- secondary figures and tables;
- primary or headline figures with a sub-threshold discrepancy, meaning < 10 % relative and < 2 pp, with no change of direction or significance.

**`TIER_1_COSMETIC_OR_BASELINE`**: the item is
- **(1a)** cosmetic anywhere in the paper, including the primary result, or
- **(1b)** a non-cosmetic discrepancy confined to baseline / descriptive numbers.

Note: a discrepancy in a baseline variable that the paper uses as a stated primary exposure or outcome is not 1b. Rate it as an outcome result.

**`TIER_U_UNASSESSABLE`**: the tier cannot be bounded to two adjacent tiers using the dossier and the packet. Examples:
- which printed value is right decides between Tier 1 and Tier 3, and nothing in the paper says which;
- the item's role (baseline vs primary) cannot be determined;
- the item depends on unavailable supplementary material in a way that leaves Tier 1 vs Tier 3 open.

## Decision rules

1. **Rate each item with an interval `[lo, hi]`.**
   - If the item's tier is certain, `lo = hi`.
   - If the item could be either of two adjacent tiers, assign `lo` and set `uncertain_up = true`.
   - If it spans Tier 1 to Tier 3, mark the item `U`.
2. **Combine items into the paper tier.**
   - Paper `lo` = the maximum item `lo`. Paper `hi` = the maximum item `hi`. A `U` item counts as `lo = 1`, `hi = 3`.
   - If paper `lo = 3`: **Tier 3**.
   - Else if paper `lo == hi`: that tier.
   - Else if `hi = lo + 1`: tier `lo`, with `uncertain_up = true`.
   - Else (`lo = 1`, `hi = 3`): **Tier U**.
3. **Prefer the paper's own statements.**
   - The paper's own designation of its primary outcome beats any inference.
   - Its own statement of which value is used elsewhere (e.g. the abstract repeats the table) is evidence for the plausible resolution.
4. **Thresholds.**
   - The 10 % relative / 2 pp threshold is applied only in 3b and in the Tier 2 sub-threshold carve-out.
   - Cosmetic % slips are ≤ 2 pp with k and N visible.
5. **Record the basis.**
   - For Tier 3, record `t3_basis` = `3a`, `3b` or `3a+3b`.
   - For every paper, record whether any rated item touches the primary or headline result at all (`touches_primary_or_headline`).
6. **No intent.** Describe displayed values only. Never speculate about why a discrepancy exists.

## Reported quantities (fixed now)

- **Population prevalence.** For each tier (1, 2, 3, U), over N_scan = 1,379 and over the JATS `research-article` domain (N = 883), as a two-phase Horvitz–Thompson estimate with:
  - the frozen-convention Wilson and Clopper–Pearson intervals;
  - the frozen joint two-phase bootstrap (B = 20,000, seed 20261217);
  - plus a finite-population census bootstrap as a secondary interval.
- **Conditional distribution.** The tier mix among confirmed papers, HT-weighted.
- **Sensitivity analyses:**
  - (i) `uncertain_up` papers promoted one tier;
  - (ii) Tier 3 restricted to `t3_basis` containing 3a;
  - (iii) Tier U resolved to its lowest (Tier 1) and highest (Tier 3) bound.
- **Agreement.** Rater A vs Rater B on the paper-level tier:
  - raw agreement;
  - unweighted Cohen's κ, with U as a separate nominal category;
  - linear-weighted κ over the ordered tiers 1 < 2 < 3, on papers where neither rater chose U.
- **Adjudication.** Every paper where the two raters' paper tiers differ goes to an adjudicator. The adjudicator sees both ratings in random order, labelled only "Rating X" and "Rating Y", plus the dossier and the packet, and decides on the evidence under this rubric. Where the raters agree, their shared tier is final.
- **Raters.** The two raters are independent model families, so their errors are less likely to be correlated:
  - Rater A = Claude subagents;
  - Rater B = Codex CLI (OpenAI).

  Neither sees the other's output, the Arm B stratum, the journal or any identifier.

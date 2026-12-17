# Conclusion-Impact Pyramid: operational rubric (frozen before rating)

Unit: one paper (packet) with >=1 CONFIRMED_DISCREPANCY in the frozen v2 audit (82 papers).
Classify the paper by its MOST SEVERE confirmed discrepancy, as recorded in the frozen adjudication note.
We judge the consequence for the paper's claims, never intent. The discrepancy itself is taken as given
(already confirmed); this step does not re-adjudicate whether it exists.

Default assumption: the deposited Source Data values are what underlie the published panel, unless the
archived caption/text shows otherwise. An error that is clearly confined to the deposit (e.g. a total
column nobody plots, a header label) is Tier 1.

## Evidence allowed
Archived abstract, figure captions, methods, supplementary-info list (archive_text_gz), the archived
workbook(s) (archive_wbs_gz), the stage-2 audit packet (all_hits + raw context), and the adjudication note.
No external lookups. No re-analysis beyond simple arithmetic on archived cells.

## Tiers
TIER_1_COSMETIC_OR_DISPLAY
  The error is in labels, headers, units, column naming, swapped header text with correct values,
  a derived/total column that is not plotted or tested, or a minor rounding/total slip, and the paper's
  quantitative claims and main conclusion are clearly unaffected.

TIER_2_SECONDARY_RESULT_AFFECTED
  The affected values are real plotted/analysed data (duplicated replicate or condition, wrong mean/SD/SEM,
  scaled/offset copy, wrong total that feeds a %), BUT they sit in
   (a) an Extended Data / Supplementary panel, or
   (b) a main-figure panel that is a control, characterisation, secondary sub-analysis or orthogonal
       validation,
  and the headline claim(s) in the abstract are carried by other, unaffected primary panels/experiments.

TIER_3_PRIMARY_CONCLUSION_OR_DIRECTION_AFFECTED
  Any of:
   (i) the affected values are in the panel(s) that are the primary evidence for an abstract-level claim
       (the specific comparison is stated in the abstract or the main-figure title as a key finding);
   (ii) the discrepancy collapses or fabricates the difference between conditions whose difference (or
        equality) IS a claimed result (e.g. treatment column == control column in the key comparison);
   (iii) it plausibly reverses or invalidates a reported significance call or effect direction;
   (iv) it pseudo-replicates n (duplicated replicates/cells) in a primary statistical test.
  An ED/Supplementary panel is Tier 3 only if the abstract claim rests mainly on that panel.

TIER_U_UNASSESSABLE
  The affected sheet cannot be mapped to a figure/claim, or the role of the affected panel in the paper's
  argument cannot be determined from the archived material without external domain knowledge or re-analysis.

## Tie-breaks
- Multiple discrepancies: take the most severe tier.
- Main-figure panel whose role (primary vs supporting) is genuinely ambiguous: choose TIER_2 if the abstract's
  headline is clearly carried by other named panels/experiments; otherwise TIER_3.
- Supplementary location with an unarchived caption is still assessable by location (secondary by
  construction) unless the abstract names it as the evidence.
- Tier 3 means "touches the primary evidence for a headline claim", not "the claim is false". Record
  claim_effect separately.

## Per-paper fields
packet_id, tier, locus (MAIN | ED | SUPP | UNKNOWN), affected_element (short), error_class
(CROSS_CONDITION_DUPLICATION | REPLICATE_DUPLICATION | SCALED_OR_OFFSET_COPY | SUMMARY_STAT_MISMATCH |
TOTAL_SUM_MISMATCH | LABEL_HEADER_UNIT | WITHIN_SERIES_REPEAT | OTHER), headline_link (DIRECT | INDIRECT | NONE |
UNKNOWN), independent_support (YES | NO | UNKNOWN), claim_effect (NONE | SUPPORT_WEAKENED | SUPPORT_UNDERMINED |
REVERSAL_DEMONSTRATED | UNKNOWN), confidence (HIGH | MEDIUM | LOW), alt_tier (the next most plausible tier),
rationale (<= 60 words).

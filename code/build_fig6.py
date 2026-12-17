#!/usr/bin/env python3
"""Render figures/fig_pyramid_6studies.png: 6-dataset Conclusion-Impact Pyramid summary figure."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT = Path(__file__).resolve().parent.parent / "figures" / "fig_pyramid_6studies.png"

BG = "#FAF8F4"
CARD = "#FFFFFF"
BORDER = "#DDD7CC"
INK = "#141D26"
MUTED = "#54606E"

C_T1 = "#E8BD76"   # Warm Amber: Tier 1 (Cosmetic / Citation / Table 1)
C_T2 = "#5E8DB8"   # Slate Blue: Tier 2 (Secondary outcome / control / subgroup)
C_T3 = "#C63D2D"   # Crimson: Tier 3 (Primary claim / endpoint)
C_TU = "#C4C9CF"   # Neutral Gray: Tier U (Unassessable)

C_RAW = "#D6821E"
C_VER = "#2D5D88"
C_TEAL = "#237063"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"],
    "axes.edgecolor": BORDER,
    "axes.linewidth": 1.0,
})

fig = plt.figure(figsize=(16, 9.2), dpi=200, facecolor=BG)

# Top editorial rule
top_ax = fig.add_axes([0.04, 0.962, 0.92, 0.008], frameon=False)
top_ax.set_xticks([]); top_ax.set_yticks([])
top_ax.add_patch(patches.Rectangle((0.0, 0.0), 0.16, 1.0, color=C_T3, transform=top_ax.transAxes))
top_ax.add_patch(patches.Rectangle((0.16, 0.0), 0.84, 1.0, color=INK, transform=top_ax.transAxes))

# Header titles
fig.text(0.04, 0.935, "CONCLUSION-IMPACT PYRAMID  ·  6 INDEPENDENTLY VERIFIED DATASETS",
         fontsize=11, fontweight="bold", color=C_T3)
fig.text(0.04, 0.896, "Most Confirmed Paper Errors Are Hygiene Slips; Only 1–3% Touch Primary Conclusions",
         fontsize=21, fontweight="bold", color=INK, fontfamily="Georgia")
fig.text(0.04, 0.864, "Left: Impact-tier composition among verified discrepancies across all 6 cohorts   |   Right: Population prevalence pyramid where denominators exist",
         fontsize=11.2, color=MUTED)

# Explicit horizontal divider below subtitle
div_ax = fig.add_axes([0.04, 0.845, 0.92, 0.002], frameon=False)
div_ax.set_xticks([]); div_ax.set_yticks([])
div_ax.add_patch(patches.Rectangle((0.0, 0.0), 1.0, 1.0, color=BORDER, transform=div_ax.transAxes))

# ---------------------------------------------------------------------------
# PANEL A (Left): 100% Stacked Impact Tiers across all 6 datasets
# ---------------------------------------------------------------------------
fig.text(0.04, 0.808, "A. Composition of Verified Findings Across All 6 Datasets",
         fontsize=13, fontweight="bold", color=INK)

axA = fig.add_axes([0.205, 0.115, 0.435, 0.615], facecolor=CARD)
for sp in ["top", "right"]:
    axA.spines[sp].set_visible(False)
axA.spines["left"].set_color(BORDER)
axA.spines["bottom"].set_color(BORDER)

rows = [
    (5.8, "Clinical Trials", "n = 92 TRUE of 15,363", 73.91, 22.83, 2.17, 1.09, "0.5–0.7% of corpus primary"),
    (4.8, "Simmons (100 OA)", "20 papers / 29 findings", 55.0, 30.0, 10.0, 5.0, "core holds · ~1–2% primary"),
    (3.8, "Nature Source Data", "n = 82 of 994 (HT-wt)", 6.0, 64.7, 25.2, 4.0, "2.53% of corpus primary"),
    (2.0, "@melissa (spot-check)", "4/4 pairs reproduced", 0.0, 50.0, 50.0, 0.0, "2/4 spot-checked primary"),
    (1.0, "audit.science p.1", "n = 20 Dec 16 snapshot", 0.0, 55.0, 45.0, 0.0, "20/20 real · 8–9/20 primary"),
    (0.0, "Blacklight / Elton RNG", "3 tier-rated named cases", 0.0, 0.0, 100.0, 0.0, "93/93, 150/150, 200/200 (<0.05%)"),
]

bar_h = 0.58
for y, lbl, sub, t1, t2, t3, tu, rnote in rows:
    left = 0.0
    for val, col, txt_col in [(t1, C_T1, INK), (t2, C_T2, "white"), (t3, C_T3, "white"), (tu, C_TU, INK)]:
        if val > 0:
            axA.barh(y, val, height=bar_h, left=left, color=col, edgecolor=CARD, linewidth=0.8, zorder=3)
            if val >= 11.0:
                axA.text(left + val / 2, y, f"{val:.0f}%" if val in (100.0, 55.0, 40.0, 35.0) else f"{val:.1f}%",
                         ha="center", va="center", fontsize=9.5, fontweight="bold", color=txt_col, zorder=4)
            left += val
    axA.text(-2.8, y + 0.11, lbl, ha="right", va="center", fontsize=10.8, fontweight="bold", color=INK)
    axA.text(-2.8, y - 0.16, sub, ha="right", va="center", fontsize=8.8, color=MUTED)
    axA.text(102.0, y, rnote, ha="left", va="center", fontsize=8.7, color=MUTED)

axA.text(1.0, 6.45, "UNFILTERED CORPUS AUDITS (PROBABILITY SAMPLES)", fontsize=9.2, fontweight="bold", color=C_VER)
axA.axhline(2.92, xmin=0.0, xmax=1.0, color=BORDER, linestyle="--", linewidth=1.0, zorder=2)
axA.text(1.0, 2.58, "TARGETED / PRE-FILTERED SLEUTH SETS (NO CORPUS DENOMINATOR)", fontsize=9.2, fontweight="bold", color=C_T3)

axA.set_xlim(0, 152)
axA.set_ylim(-0.6, 6.80)
axA.set_xticks([0, 25, 50, 75, 100])
axA.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=9.5, color=MUTED)
axA.set_yticks([])
axA.grid(axis="x", linestyle=":", color="#E6E1D7", zorder=0)
axA.set_xlabel("Share of verified discrepancies by conclusion-impact tier (%)", fontsize=10.5, color=INK, labelpad=8)

leg_patches = [
    patches.Patch(color=C_T1, label="Tier 1: Cosmetic / Citation / Table 1"),
    patches.Patch(color=C_T2, label="Tier 2: Secondary / Control"),
    patches.Patch(color=C_T3, label="Tier 3: Primary Claim / Endpoint"),
    patches.Patch(color=C_TU, label="Tier U: Unassessable"),
]
fig.legend(handles=leg_patches, loc="upper left", bbox_to_anchor=(0.036, 0.798),
           ncol=2, frameon=False, fontsize=9.3, handlelength=1.4, columnspacing=1.5)

# ---------------------------------------------------------------------------
# PANEL B (Right): Population Prevalence Funnel (% of Audited Corpus)
# ---------------------------------------------------------------------------
fig.text(0.675, 0.808, "B. Corpus Prevalence Funnel",
         fontsize=13, fontweight="bold", color=INK)

axB = fig.add_axes([0.725, 0.235, 0.235, 0.495], facecolor=CARD)
for sp in ["top", "right"]:
    axB.spines[sp].set_visible(False)
axB.spines["left"].set_color(BORDER)
axB.spines["bottom"].set_color(BORDER)

cohorts = [
    ("Clinical Trials\n(N = 15,363)", 27.18, 21.19, 0.46, "0.46–0.69%"),
    ("Nature Data\n(N = 994)", 31.29, 10.02, 2.53, "1.72–3.70%"),
    ("Simmons OA\n(N = 100)", 57.00, 20.00, 2.00, "1–2/100 (+1 U)"),
]

y_centers = [2.2, 1.1, 0.0]
dy = 0.22
h_b = 0.19

for yc, (cname, raw_v, ver_v, t3_v, ci_txt) in zip(y_centers, cohorts):
    axB.barh(yc + dy, raw_v, height=h_b, color=C_RAW, alpha=0.85, zorder=3)
    axB.text(raw_v + 1.2, yc + dy, f"{raw_v:.1f}% raw flags", va="center", ha="left", fontsize=8.8, color=C_RAW, fontweight="bold")
    axB.barh(yc, ver_v, height=h_b, color=C_VER, alpha=0.90, zorder=3)
    axB.text(ver_v + 1.2, yc, f"{ver_v:.1f}% verified", va="center", ha="left", fontsize=8.8, color=C_VER, fontweight="bold")
    axB.barh(yc - dy, t3_v, height=h_b, color=C_T3, zorder=4)
    lbl_t3 = f"{t3_v:.2f}% primary ({ci_txt})" if t3_v != 1.0 else f"1.0% primary ({ci_txt})"
    axB.text(max(t3_v, 1.2) + 1.3, yc - dy, lbl_t3, va="center", ha="left", fontsize=8.8, color=C_T3, fontweight="bold")

axB.set_yticks(y_centers)
axB.set_yticklabels([c[0] for c in cohorts], fontsize=9.8, fontweight="bold", color=INK)
axB.set_xlim(0, 82)
axB.set_ylim(-0.55, 2.72)
axB.set_xticks([0, 15, 30, 45, 60])
axB.set_xticklabels(["0%", "15%", "30%", "45%", "60%"], fontsize=9.5, color=MUTED)
axB.grid(axis="x", linestyle=":", color="#E6E1D7", zorder=0)
axB.set_xlabel("Prevalence among all audited papers (%)", fontsize=10.5, color=INK, labelpad=8)

legB = [
    patches.Patch(color=C_RAW, alpha=0.85, label="Raw flags"),
    patches.Patch(color=C_VER, alpha=0.90, label="Verified errors"),
    patches.Patch(color=C_T3, label="Tier 3 (Primary)"),
]
fig.legend(handles=legB, loc="upper left", bbox_to_anchor=(0.672, 0.790),
           ncol=3, frameon=False, fontsize=9.0, handlelength=1.1, columnspacing=1.1)

# Summary takeaway box under Panel B
note_ax = fig.add_axes([0.675, 0.080, 0.288, 0.095], frameon=False)
note_ax.set_xticks([]); note_ax.set_yticks([])
note_ax.add_patch(patches.FancyBboxPatch((0.0, 0.0), 1.0, 1.0, boxstyle="round,pad=0.02,rounding_size=0.06",
                                         facecolor="#E8F4F1", edgecolor=C_TEAL, linewidth=1.5, transform=note_ax.transAxes))
note_ax.text(0.05, 0.67, "0 proven conclusion reversals across 82 Nature papers",
             fontsize=9.5, fontweight="bold", color=C_TEAL, transform=note_ax.transAxes)
note_ax.text(0.05, 0.28, "RNG screens (Blacklight/Elton) hit <0.05% of 1M–8M scanned,\nwith 3/3 tier-checked named cases affecting primary evidence.",
             fontsize=8.5, color=INK, transform=note_ax.transAxes, va="center")

# Footer
fig.text(0.04, 0.025,
         "Sources: Clinical Trials XML audit (N=15,363); Nature Source Data Census v2 (N=994); independent re-checks of Simmons (deniabilitylabs), @melissa (rtrd.dev), audit.science p.1, and Blacklight/Metascience Observatory (Dec 2026).",
         fontsize=8.8, color=MUTED)
fig.text(0.96, 0.025, "@rpinho_sci", fontsize=9.8, fontweight="bold", color=INK, ha="right")

OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, dpi=200, facecolor=BG)
plt.close(fig)
print("Saved", OUT)

"""2026-12-05: Extra schooling goes with bigger pay gains for women.

Finding (moderator): across 139 economies, each extra year of schooling went
with about 9% higher earnings for men and 11% for women (Montenegro &
Patrinos, World Bank 2014, 819 harmonised household surveys, same model for
every survey). Women's premium was higher in every region and at every level of
schooling. Reviews of 1,120 estimates (Psacharopoulos & Patrinos 2018) and
separate studies (Schultz 1993; Dougherty 2005) find the same gap.

Data: values transcribed from Tables 3a and 3b of the 2014 paper and asserted
against the saved text. The gaps (women minus men) are computed here.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from pix import style as px  # noqa: E402
from pix.style import INDIGO, INK, INK_2, INK_3, PAPER, PAPER_2, SIGNAL, TAUPE  # noqa: E402

NO = px.issue_number(HERE)
DATE = "2026-12-05"

# ---------------------------------------------------------------- data ------
reg = pd.read_csv(HERE / "data/regions.csv")
lev = pd.read_csv(HERE / "data/levels.csv")
mp = re.sub(r"\s+", " ", (HERE / "data/montenegro_patrinos_2014_excerpt.txt").read_text())
pp = re.sub(r"\s+", " ", (HERE / "data/psacharopoulos_patrinos_2018_excerpt.txt").read_text())
oa = re.sub(r"\s+", " ", (HERE / "data/openalex_abstracts.txt").read_text())

for _, r in reg.iterrows():   # Table 3a: total, male, female returns, then years of schooling (3 cols), then N
    pat = rf"[\d.]+ {r.men} {r.women} [\d.]+ [\d.]+ [\d.]+ {r.n_economies}\b"
    assert re.search(pat, mp), (r.region, pat)
assert "All economies 11.5 6.8 14.6 10.1 6.7 14.4 13.2 8.2 16.1" in mp       # Table 3b, all economies
for c in ["the rate of return to another year of schooling is 9.6 percent, and for females the rate of returns is much "
          "higher, at 11.7 percent. All of these estimates are based on 819 observations from 139 economies between 1970 "
          "and 2013"]:
    assert c in mp, c
assert "private returns to female education exceed that of males by about two percentage points" in pp
assert "a database of 1,120 estimates in 139 countries" in pp
assert "about 9 percent" in pp
assert "Sample selection bias caused by analyses of only wage earners does not appear to lower women's private returns" in oa
assert "appear to account for about half of the differential in the returns to schooling" in oa

reg["gap"] = (reg.women - reg.men).round(1)
lev["gap"] = (lev.women - lev.men).round(1)
allr = reg.set_index("region").loc["All economies"]
regions = reg[reg.region != "All economies"].sort_values("women").reset_index(drop=True)
assert (regions.gap > 0).all() and (lev.gap > 0).all()
big = regions.loc[regions.gap.idxmax()]
small = regions.loc[regions.gap.idxmin()]

print(f"All 139 economies (latest survey each): extra year of schooling -> men +{allr.men}%, women +{allr.women}% "
      f"(gap {allr.gap} points)")
print("All 819 surveys, 1970-2013: men 9.6%, women 11.7%")
for _, r in regions.iterrows():
    print(f"  {r.region} ({r.n_economies}): men {r.men}%, women {r.women}%, gap {r.gap}")
print(f"largest gap: {big.region} {big.gap}; smallest: {small.region} {small.gap}")
for _, r in lev.iterrows():
    print(f"  {r.level}: men {r.men}%, women {r.women}%, gap {r.gap}")
print("Psacharopoulos & Patrinos 2018 (1,120 estimates, 139 countries): women's returns exceed men's by about 2 points")

# ---------------------------------------------------------------- figure ----
fig = px.plate(12, 16.4)
px.masthead(fig, DATE, NO)
y = px.headline(
    fig, "Economics & work · Schooling and pay",
    "Extra schooling goes with bigger\npay gains *for women*",
    f"In the latest wage survey from 139 economies, each extra year of schooling went with {allr.men}% higher earnings for men\n"
    f"and {allr.women}% for women. Women's premium was higher in every region, and at every level of schooling on average.",
    size=50,
)
y = px.evidence(fig, y - 0.022, [
    ("Study", "Same earnings model fitted to\nharmonised household surveys"),
    ("Sample", "819 surveys, 139 economies,\n1970 to 2013; wage earners"),
    ("Source", "Montenegro & Patrinos\nWorld Bank, 2014"),
    ("Consistent with", "Psacharopoulos & Patrinos 2018\nSchultz 1993 · Dougherty 2005"),
], widths=[0.27, 0.26, 0.18, 0.29])

# --- 01: by region, dumbbells -------------------------------------------------------
top1 = y - 0.07
h1 = 0.25
ax = fig.add_axes([px.LEFT + 0.24, top1 - h1, px.WIDTH - 0.24 - 0.13, h1])
rows = list(regions.itertuples()) + [None, allr]
n = len(rows)
for i, r in enumerate(rows):
    if r is None:
        continue
    yy = n - 1 - i
    is_all = i == n - 1
    ax.plot([r.men, r.women], [yy, yy], color=TAUPE, lw=3, zorder=1, solid_capstyle="butt")
    ax.scatter([r.men], [yy], s=80 if is_all else 60, color=INDIGO, edgecolor=PAPER, lw=0.8, zorder=3)
    ax.scatter([r.women], [yy], s=80 if is_all else 60, color=SIGNAL, edgecolor=PAPER, lw=0.8, zorder=3)
    ax.text(r.men - 0.2, yy, f"{r.men}", ha="right", va="center", fontsize=10, family=px.MONO, color=INDIGO)
    ax.text(r.women + 0.2, yy, f"{r.women}", ha="left", va="center", fontsize=10, family=px.MONO, color=SIGNAL)
    name = "All 139 economies" if is_all else r.region
    nn = "" if is_all else f"  ({r.n_economies})"
    ax.text(-0.02, yy, name + nn, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=10.5, color=INK,
            weight="semibold" if is_all else "normal")
    ax.text(1.02, yy, f"+{r.gap}", transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=10,
            family=px.MONO, color=INK)
ax.axhline(1, color=INK_3, lw=0.6)
top = n - 1
ax.text(regions.loc[n - 3, "men"] if False else 6.2, top + 0.75, "Men", color=INDIGO, fontsize=10, weight="semibold",
        ha="center")
ax.text(1.02, top + 0.75, "Gap", transform=ax.get_yaxis_transform(), ha="left", fontsize=9.5, color=INK_2)
ax.set_xlim(5, 16)
ax.set_ylim(-0.6, n - 0.1)
ax.set_yticks([])
ax.set_xticks([6, 8, 10, 12, 14, 16])
ax.grid(axis="x")
ax.set_xlabel("% higher earnings per extra year of schooling")
px.mono_ticks(ax)
hdr = fig.add_axes([px.LEFT, top1 - h1, 0.01, h1])
hdr.axis("off")
px.panel(hdr, 1, "Earnings premium per year of schooling, men and women, by region",
         "Average across each region's economies, latest survey each (number of economies). No intervals reported.",
         pad=0.55)
# legend labels placed on the first row
r0 = regions.iloc[0]
ax.texts[-2].set_visible(False)
ax.text(r0.men, top + 0.55, "Men", color=INDIGO, fontsize=10, weight="semibold", ha="center", va="bottom")
ax.text(r0.women, top + 0.55, "Women", color=SIGNAL, fontsize=10, weight="semibold", ha="center", va="bottom")

# --- 02: by level of schooling -----------------------------------------------------------
top2 = top1 - h1 - 0.12
h2 = 0.13
ax2 = fig.add_axes([px.LEFT + 0.24, top2 - h2, px.WIDTH - 0.24 - 0.13, h2])
labels = {"Primary": "Primary school", "Secondary": "Secondary school", "Tertiary": "University"}
for i, r in enumerate(lev.itertuples()):
    yy = len(lev) - 1 - i
    ax2.barh(yy + 0.17, r.men, height=0.32, color=INDIGO, zorder=2)
    ax2.barh(yy - 0.17, r.women, height=0.32, color=SIGNAL, zorder=2)
    ax2.text(r.men + 0.2, yy + 0.17, f"{r.men}", va="center", fontsize=10, family=px.MONO, color=INDIGO)
    ax2.text(r.women + 0.2, yy - 0.17, f"{r.women}", va="center", fontsize=10, family=px.MONO, color=SIGNAL)
    ax2.text(-0.02, yy, labels[r.level], transform=ax2.get_yaxis_transform(), ha="right", va="center", fontsize=10.5,
             color=INK)
ax2.set_xlim(0, 18)
ax2.set_ylim(-0.6, len(lev) - 0.4)
ax2.set_yticks([])
ax2.set_xticks([0, 4, 8, 12, 16])
ax2.grid(axis="x")
ax2.set_xlabel("% higher earnings per extra year at that level (all economies)")
px.mono_ticks(ax2)
hdr2 = fig.add_axes([px.LEFT, top2 - h2, 0.01, h2])
hdr2.axis("off")
px.panel(hdr2, 2, "On average, the gap holds at every level of schooling",
         "Blue: men. Red: women. Average across economies; within some regions men's premium is higher at one level.", pad=0.55)

px.footer(fig,
          "DATA  Montenegro & Patrinos, World Bank Policy Research WP 7020 (2014), Tables 3a and 3b; Psacharopoulos & Patrinos,\n"
          "      Education Economics 26:445 (2018). Gaps computed here. Earnings models control for experience; wage earners only.\n"
          "NOTE  Associations, not causal effects; how much of the premium schooling itself causes is still debated.",
          NO)
px.save(fig, HERE)
print("saved")

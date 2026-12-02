"""2026-12-02: US folic acid fortification cut neural tube defects 35%.

Finding (effect): after the United States made folic acid fortification of
enriched grain mandatory in 1998, the prevalence of anencephaly and spina
bifida fell from 10.7 to 7.0 per 10,000 live births (programmes with prenatal
ascertainment), a 35% fall, or about 1,326 affected births averted a year
(Williams et al., MMWR 2015). Canada saw a 46% fall (De Wals et al., NEJM
2007), and randomised trials of folic acid supplements show the cause
(De-Regil et al., Cochrane 2015).

Data: values transcribed from the MMWR table and the abstracts. The averted
births and the percentage fall are recomputed from the table and asserted.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd
from matplotlib.ticker import FuncFormatter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from pix import style as px  # noqa: E402
from pix.style import INDIGO, INK, INK_2, INK_3, PAPER, PAPER_2, SIGNAL, TAUPE  # noqa: E402

NO = px.issue_number(HERE)
DATE = "2026-12-02"

# ---------------------------------------------------------------- data ------
u = pd.read_csv(HERE / "data/us_prevalence.csv").set_index("period")
mm = re.sub(r"\s+", " ", (HERE / "data/williams_2015_mmwr_excerpt.txt").read_text())
ab = re.sub(r"\s+", " ", (HERE / "data/pubmed_abstracts.txt").read_text())
for c in [
    "Anencephaly and spina bifida Programs with prenatal ascertainment † Prevalence 10.7 7.3 7.6 6.4 6.9 7.2 6.5 7.0",
    "Spina bifida Programs with prenatal ascertainment † Prevalence 6.5 4.0 4.5 3.7 4.0 4.4 3.7 4.0",
    "Anencephaly Programs with prenatal ascertainment † Prevalence 4.2 3.3 3.2 2.7 2.9 2.9 2.8 2.9",
    "4,177 (3,876–4,479)", "2,851 (2,754–2,948) 1,326 (1,122–1,531)",
    "a greater reduction (35%) was observed among programs with prenatal ascertainment",
    "140 μ g of folic acid per 100 g",
]:
    assert c in mm, c
for c in [
    "decreased from 1.58 per 1000 births before fortification to 0.86 per 1000 births during the full-fortification "
    "period, a 46% reduction (95% confidence interval, 40 to 51)",
    "greater for spina bifida (a decrease of 53%) than for anencephaly and encephalocele (decreases of 38% and 31%",
    "(risk ratio (RR) 0.31, 95% confidence interval (CI) 0.17 to 0.58); five studies; 6708 births",
    "lower in studies of LBs, stillbirths, and terminations of pregnancy in regions with mandatory (35.22 per 100,000 LBs) "
    "versus voluntary (52.29 per 100,000 LBs)",
]:
    assert c in ab, c

pre, post = u.loc["1995-1996"], u.loc["1999-2011"]
fall = 1 - post.total / pre.total
averted = pre.total_annual_cases - post.total_annual_cases
assert round(fall, 2) == 0.35 and averted == 1326
# the table's annual cases equal prevalence x births, within rounding of the prevalence
assert abs(pre.total / 1e4 * pre.annual_births - pre.total_annual_cases) < 0.006 * pre.annual_births / 1e4 * 100
sb_fall = 1 - post.spina_bifida / pre.spina_bifida
an_fall = 1 - post.anencephaly / pre.anencephaly

CAN = dict(pre=1.58, post=0.86, red=46, lo=40, hi=51)
RCT = dict(rr=0.31, lo=0.17, hi=0.58)
ATTA = dict(mand=35.22, vol=52.29)

print(f"US (Williams 2015, programmes with prenatal ascertainment): anencephaly + spina bifida per 10,000 live births "
      f"{pre.total} (1995-96) -> {post.total} (1999-2011), down {fall:.0%}; spina bifida {pre.spina_bifida} -> "
      f"{post.spina_bifida} ({sb_fall:.0%}), anencephaly {pre.anencephaly} -> {post.anencephaly} ({an_fall:.0%})")
print(f"  annual affected births {pre.total_annual_cases:,.0f} -> {post.total_annual_cases:,.0f}; averted {averted:,.0f} "
      f"(95% CI 1,122-1,531)")
print(f"Canada (De Wals 2007): {CAN['pre']} -> {CAN['post']} per 1,000 births, {CAN['red']}% reduction "
      f"({CAN['lo']}-{CAN['hi']})")
print(f"Randomised trials (Cochrane 2015): RR {RCT['rr']} ({RCT['lo']}-{RCT['hi']}), {1 - RCT['rr']:.0%} fewer NTDs "
      f"({1 - RCT['hi']:.0%} to {1 - RCT['lo']:.0%})")
print(f"Global (Atta 2016): spina bifida {ATTA['mand']} vs {ATTA['vol']} per 100,000 births, mandatory vs voluntary")

# ---------------------------------------------------------------- figure ----
fig = px.plate(12, 16.4)
px.masthead(fig, DATE, NO)
y = px.headline(
    fig, "Food & farming · Folic acid",
    "US folic acid fortification cut\nneural tube defects *35%*",
    f"After the US required folic acid in enriched flour and grain in 1998, spina bifida and anencephaly fell from {pre.total}\n"
    f"to {post.total} per 10,000 live births, {fall:.0%} fewer: about {round(averted, -2):,.0f} affected pregnancies averted each year.",
    size=50,
)
y = px.evidence(fig, y - 0.022, [
    ("Study", "Natural experiment: births before\nand after mandatory fortification"),
    ("Sample", "8 of 19 US programmes (those counting\nterminations); scaled to ~4m births"),
    ("Source", "Williams et al.\nCDC MMWR, 2015"),
    ("Consistent with", "De Wals et al. NEJM 2007 (Canada)\nCochrane 2015 trials · Atta 2016"),
], widths=[0.29, 0.27, 0.16, 0.28])

# --- 01: US before and after ----------------------------------------------------------
top1 = y - 0.07
h1 = 0.21
ax = fig.add_axes([px.LEFT, top1 - h1, px.WIDTH - 0.14, h1])
periods = list(u.index[:-1])
xs = list(range(len(periods)))
xs = [0] + [i + 0.8 for i in xs[1:]]
for x, p in zip(xs, periods):
    r = u.loc[p]
    col_sb, col_an = (TAUPE, PAPER_2) if p == "1995-1996" else (SIGNAL, "#f0b8a6")
    ax.bar(x, r.spina_bifida, width=0.62, color=col_sb, zorder=2)
    ax.bar(x, r.anencephaly, bottom=r.spina_bifida, width=0.62, color=col_an, zorder=2, edgecolor=PAPER, lw=0.5)
    ax.text(x, r.total + 0.25, f"{r.total}", ha="center", va="bottom", fontsize=11, family=px.MONO,
            color=INK if p == "1995-1996" else SIGNAL)
ax.axvline(0.9, color=INK, lw=0.8, ls=(0, (3, 2)))
ax.text(0.95, 11.6, "1998: folic acid\nrequired in grain", fontsize=9.5, color=INK, va="top", ha="left")
ax.text(xs[-1] + 0.4, u.loc["2009-2011"].spina_bifida / 2, "Spina bifida", fontsize=9.5, color=SIGNAL, va="center")
ax.text(xs[-1] + 0.4, u.loc["2009-2011"].spina_bifida + u.loc["2009-2011"].anencephaly / 2, "Anencephaly", fontsize=9.5,
        color=INK_2, va="center")
ax.set_xticks(xs)
ax.set_xticklabels([p.replace("-", "–") for p in periods])
ax.set_xlim(-0.6, xs[-1] + 1.6)
ax.set_ylim(0, 12.5)
ax.set_yticks([0, 2, 4, 6, 8, 10, 12])
ax.grid(axis="y")
ax.set_ylabel("Per 10,000 live births")
px.mono_ticks(ax)
px.panel(ax, 1, "United States: spina bifida and anencephaly before and after fortification",
         "8 programmes that also count stillbirths and terminations; cases per 10,000 live births. 1997–98 (optional) left out.", pad=0.55)

# --- 02: three lines of evidence -------------------------------------------------------
top2 = top1 - h1 - 0.12
h2 = 0.16
ax2 = fig.add_axes([px.LEFT + 0.3, top2 - h2, px.WIDTH - 0.3 - 0.2, h2])
rows = [("United States, after\nfortification (1999–2011)", fall * 100, None, None, SIGNAL),
        ("Canada, full\nfortification period", CAN["red"], CAN["lo"], CAN["hi"], SIGNAL),
        ("Trials of folic acid supplements\n(many in repeat pregnancies)", (1 - RCT["rr"]) * 100, (1 - RCT["hi"]) * 100,
         (1 - RCT["lo"]) * 100, INDIGO)]
for i, (lab, v, lo, hi, col) in enumerate(rows):
    yy = len(rows) - 1 - i
    ax2.barh(yy, v, height=0.55, color=col, zorder=2)
    if lo is not None:
        ax2.plot([lo, hi], [yy, yy], color=INK, lw=1, zorder=3)
    ax2.text((hi or v) + 1.5, yy, f"{v:.0f}%" + (f"  ({lo:.0f}–{hi:.0f})" if lo is not None else ""), va="center",
             fontsize=11, family=px.MONO, color=col)
    ax2.text(-0.02, yy, lab, transform=ax2.get_yaxis_transform(), ha="right", va="center", fontsize=10.5, color=INK,
             linespacing=1.25)
ax2.set_xlim(0, 100)
ax2.set_ylim(-0.6, len(rows) - 0.4)
ax2.set_yticks([])
ax2.set_xticks([0, 25, 50, 75, 100])
ax2.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}%"))
ax2.grid(axis="x")
ax2.set_xlabel("Fewer neural tube defects (95% CI where reported)")
px.mono_ticks(ax2)
hdr = fig.add_axes([px.LEFT, top2 - h2, 0.01, h2])
hdr.axis("off")
px.panel(hdr, 2, "Similar falls in Canada; larger in trials of supplements",
         "Canada: De Wals et al. 2007. Trials: Cochrane 2015, 5 trials, 6,708 births, RR 0.31, occurrence and recurrence. US: no CI.",
         pad=0.55)

px.footer(fig,
          "DATA  Williams et al., MMWR 64:1 (2015), Table (8 programmes with prenatal ascertainment; all 19 programmes: 28%);\n"
          "      De Wals et al., NEJM 357:135 (2007); De-Regil et al., Cochrane CD007950 (2015). 35% and 1,326 recomputed from the table.\n"
          "NOTE  US rates were already falling before 1998; some of the fall may predate the mandate.",
          NO)
px.save(fig, HERE)
print("saved")

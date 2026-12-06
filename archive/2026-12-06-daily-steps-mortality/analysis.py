"""2026-12-06: Death rates fall steeply up to about 6,000 daily steps.

Finding (dose-response): in 15 cohorts (47,471 adults, 3,013 deaths), people in
the second quartile of daily steps (median 5,801) had a 40% lower death rate
than those in the lowest (median 3,553), and further quartiles added less:
45% lower at 7,842 and 53% lower at 10,901 (Paluch et al., Lancet Public Health
2022). A 2025 meta-analysis found 47% lower at 7,000 vs 2,000 steps (Ding et
al.). The link was stronger in studies with short follow-up, a sign that some
of it reflects ill people walking less.

Data: hazard ratios transcribed from the papers' text, each asserted against
the saved text. Percentages are 1 - HR, computed here.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from pix import style as px  # noqa: E402
from pix.style import INDIGO, INK, INK_2, INK_3, PAPER, PAPER_2, SIGNAL, TAUPE  # noqa: E402

NO = px.issue_number(HERE)
DATE = "2026-12-06"

# ---------------------------------------------------------------- data ------
t = pd.read_csv(HERE / "data/transcribed.csv")
pal = re.sub(r"\s+", " ", (HERE / "data/paluch_2022_excerpt.txt").read_text())
ab = re.sub(r"\s+", " ", (HERE / "data/pubmed_abstracts_paluch_banach.txt").read_text())
ding = re.sub(r"\s+", " ", (HERE / "data/pubmed_abstract_ding_2025.txt").read_text())
for c in [
    "The total sample included 47 471 adults, among whom there were 3013 deaths",
    "Quartile median steps per day were 3553 for quartile 1, 5801 for quartile 2, 7842 for quartile 3, and 10 901 for "
    "quartile 4. Compared with the lowest quartile, the adjusted HR for all-cause mortality was 0.60 (95% CI 0.51–0.71) "
    "for quartile 2, 0.55 (0.49–0.62) for quartile 3, and 0.47 (0.39–0.57) for quartile 4",
    "until 6000–8000 steps per day and among adults younger than 60 years until 8000–10 000 steps per day",
    "stronger in the six studies with fewer than 6 years of follow-up (HR 0.32 [95% CI 0.25–0.41]) than among the nine "
    "studies with 6 years of follow-up or more (0.57 [0.49–0.66])",
    "median follow-up of 7.1 years",
]:
    assert c in pal, c
assert "7000 steps per day was associated with a 47% lower risk of all-cause mortality (HR 0·53 [95% CI 0·46-0·60]" in ding
assert "31 studies from 24 cohorts were included in meta-analyses" in ding
assert "inflection points at around 5000-7000 steps per day" in ding
assert "A 1000-step increment was associated with a 15% decreased risk of all-cause mortality [hazard ratio (HR) 0.85; " \
       "95% confidence interval (CI) 0.81-0.91" in ab
assert "Seventeen cohort studies with a total of 226 889 participants" in ab

q = t[t.study.eq("Paluch 2022") & t.comparison.str.startswith("quartile")].reset_index(drop=True)
q["red"] = (1 - q.hr) * 100
d = t[t.study.eq("Ding 2025")].iloc[0]
short = t[t.comparison.str.contains("<6")].iloc[0]
long_ = t[t.comparison.str.contains(">=6")].iloc[0]

print("Paluch 2022 (15 cohorts, 47,471 adults, 3,013 deaths, median follow-up 7.1 y): all-cause mortality vs quartile 1")
for _, r in q.iterrows():
    extra = "" if pd.isna(r.lo) else f" ({r.lo:.2f}-{r.hi:.2f}), {r.red:.0f}% lower"
    print(f"  median {r.steps:,.0f} steps/day: HR {r.hr:.2f}{extra}")
print(f"  share of the Q4 reduction reached by Q2: {q.red[1] / q.red[3]:.0%}")
print(f"  Q4 vs Q1 by follow-up: <6 y HR {short.hr} ({short.lo}-{short.hi}); >=6 y HR {long_.hr} ({long_.lo}-{long_.hi})")
print(f"Ding 2025 (31 studies, 24 cohorts): 7,000 vs 2,000 steps HR {d.hr} ({d.lo}-{d.hi}), {1 - d.hr:.0%} lower")
print("Banach 2023 (17 cohorts, 226,889 people): HR 0.85 (0.81-0.91) per 1,000 more steps a day")

# ---------------------------------------------------------------- figure ----
fig = px.plate(12, 16.4)
px.masthead(fig, DATE, NO)
y = px.headline(
    fig, "Health · Walking",
    "Death rates fall steeply up to\n*about 6,000 daily steps*",
    f"In 15 cohorts, adults taking a median {q.steps[1]:,.0f} steps a day had a {q.red[1]:.0f}% lower death rate than those taking\n"
    f"{q.steps[0]:,.0f}. More steps went with smaller further drops: {q.red[2]:.0f}% lower at {q.steps[2]:,.0f} and {q.red[3]:.0f}% at {q.steps[3]:,.0f}.",
    size=50,
)
y = px.evidence(fig, y - 0.022, [
    ("Study", "Meta-analysis of cohorts with\nstep counts measured by device"),
    ("Sample", "47,471 adults, 3,013 deaths,\n15 cohorts, about 7 years"),
    ("Source", "Paluch et al.\nLancet Public Health, 2022"),
    ("Consistent with", "Ding et al. 2025 (31 studies)\nBanach et al. 2023 (17 cohorts)"),
], widths=[0.27, 0.24, 0.21, 0.28])

# --- 01: dose-response by quartile ---------------------------------------------------
top1 = y - 0.07
h1 = 0.24
ax = fig.add_axes([px.LEFT, top1 - h1, px.WIDTH - 0.12, h1])
ax.plot(q.steps, q.hr, color=SIGNAL, lw=1.6, zorder=2)
for i, r in q.iterrows():
    if not pd.isna(r.lo):
        ax.plot([r.steps, r.steps], [r.lo, r.hi], color=SIGNAL, lw=2, alpha=0.5, solid_capstyle="round", zorder=1)
    ax.scatter([r.steps], [r.hr], s=70, color=INK if i == 0 else SIGNAL, edgecolor=PAPER, lw=0.8, zorder=3)
    lab = "1.00\nreference" if i == 0 else f"{r.hr:.2f}\n{r.red:.0f}% lower"
    ax.text(r.steps + (220 if i == 0 else 160), r.hr + (0.1 if i == 0 else -0.05), lab, fontsize=10, family=px.MONO,
            color=INK if i == 0 else SIGNAL, va="top", ha="left", linespacing=1.2)
ax.axhline(1, color=INK_3, lw=0.7, ls=(0, (3, 2)))
ax.set_xlim(2500, 12500)
ax.set_ylim(0.3, 1.12)
ax.set_xticks([3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000, 11000, 12000])
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
ax.set_yticks([0.4, 0.6, 0.8, 1.0])
ax.grid(axis="y")
ax.set_xlabel("Steps a day (median of each quarter of participants)")
ax.set_ylabel("Hazard ratio for death\n(lowest quarter = 1)")
px.mono_ticks(ax)
px.panel(ax, 1, "Death rate by daily steps, four quarters of 47,471 adults",
         "Adjusted hazard ratios with 95% CIs. In the paper's spline model, risk levels off at 6,000 to 8,000 steps at 60+.", pad=0.55)

# --- 02: forest -------------------------------------------------------------------------
top2 = top1 - h1 - 0.12
h2 = 0.14
ax2 = fig.add_axes([px.LEFT + 0.32, top2 - h2, px.WIDTH - 0.32 - 0.2, h2])
rows = [("Paluch 2022: top vs bottom quarter\nall 15 cohorts", q.hr[3], q.lo[3], q.hi[3], SIGNAL),
        ("Same, 6 studies followed\nunder 6 years", short.hr, short.lo, short.hi, TAUPE),
        ("Same, 9 studies followed\n6 years or more", long_.hr, long_.lo, long_.hi, TAUPE),
        ("Ding 2025: 7,000 vs 2,000 steps\n14 studies", d.hr, d.lo, d.hi, INDIGO)]
for i, (lab, hr, lo, hi, col) in enumerate(rows):
    yy = len(rows) - 1 - i
    ax2.plot([lo, hi], [yy, yy], color=col if col != TAUPE else INK_2, lw=2, solid_capstyle="round", zorder=2)
    ax2.scatter([hr], [yy], s=70, marker="s", color=col, edgecolor=PAPER, lw=0.8, zorder=3)
    ax2.text(1.02, yy, f"{hr:.2f}  ({lo:.2f}–{hi:.2f})", transform=ax2.get_yaxis_transform(), va="center", fontsize=10.5,
             family=px.MONO, color=col if col != TAUPE else INK_2)
    ax2.text(-0.02, yy, lab, transform=ax2.get_yaxis_transform(), ha="right", va="center", fontsize=10, color=INK,
             linespacing=1.2)
ax2.axvline(1, color=INK, lw=0.8)
ax2.set_xlim(0.2, 1.05)
ax2.set_ylim(-0.6, len(rows) - 0.4)
ax2.set_yticks([])
ax2.set_xticks([0.2, 0.4, 0.6, 0.8, 1.0])
ax2.grid(axis="x")
ax2.set_xlabel("Hazard ratio for death (95% CI); below 1 = lower death rate")
px.mono_ticks(ax2)
hdr = fig.add_axes([px.LEFT, top2 - h2, 0.01, h2])
hdr.axis("off")
px.panel(hdr, 2, "The link is weaker with longer follow-up",
         "Possibly because some people walk less because they are already ill. Groups of studies also differ in other ways.", pad=0.55)

px.footer(fig,
          "DATA  Paluch et al., Lancet Public Health 7:e219 (2022); Ding et al., Lancet Public Health 10:e668 (2025);\n"
          "      Banach et al., Eur J Prev Cardiol 30:1975 (2023). Hazard ratios transcribed from the text; % lower = 1 − HR.\n"
          "NOTE  Observational cohorts; hazard ratios adjusted for other risk factors. Not proof that walking more causes the drop.",
          NO)
px.save(fig, HERE)
print("saved")

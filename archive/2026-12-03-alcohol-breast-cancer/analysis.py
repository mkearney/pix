"""2026-12-03: Breast cancer risk rises about 7% per daily drink.

Finding (dose-response): pooling individual data from 53 studies (58,515 women
with breast cancer, 95,067 without), the relative risk of breast cancer rose
7.1% (95% CI 5.5 to 8.7) for each extra 10 g of alcohol a day, about one drink
(Collaborative Group on Hormonal Factors in Breast Cancer, Br J Cancer 2002).
Applied to rich-country incidence around 1990, the cumulative risk by age 80
went from 8.8 per 100 non-drinkers to 13.3 per 100 at six drinks a day. A
cohort of 1.28 million women and a 2020 meta-analysis of 22 cohorts found
similar or larger rises per 10 g.

Data: values transcribed from the paper's text and abstracts, each asserted
against the saved text. The paper's cumulative incidence series is reproduced
here as 8.8 x 1.071^drinks and asserted to match to one decimal. The shaded
band (8.8 x 1.055^d to 8.8 x 1.087^d) and the placing of the two category
estimates on the absolute scale are derived here, not published.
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
DATE = "2026-12-03"

# ---------------------------------------------------------------- data ------
t = pd.read_csv(HERE / "data/transcribed.csv")
ft = re.sub(r"\s+", " ", (HERE / "data/cghfbc_2002_excerpt.txt").read_text())
ab = re.sub(r"\s+", " ", (HERE / "data/pubmed_abstracts.txt").read_text())
for c in [
    "The cumulative incidence of breast cancer by age 80 years is estimated to increase from 8.8 per 100 women in "
    "non-drinkers to 9.4, 10.1, 10.8, 11.6, 12.4 and 13.3, respectively, per 100 women consuming an average of 1, 2, "
    "3, 4, 5 and 6 alcoholic drinks each day",
    "1.46 (0.060, P <0.00001) for a consumption of ⩾45 g per day, where the average consumption was 57 g per day",
    "increases of 7.4% and 5.0% per 10 g per day, respectively",
    "the possibility of a threshold dose of alcohol cannot be reliably assessed",
    "The average consumption of alcohol reported by controls from developed countries was 6.0 g per day",
]:
    assert c in ft, c
for c in [
    "the relative risk of breast cancer was 1.32 (1.19-1.45, P<0.00001) for an intake of 35-44 g per day alcohol, and "
    "1.46 (1.33-1.61, P<0.00001) for >/=45 g per day alcohol. The relative risk of breast cancer increased by 7.1% "
    "(95% CI 5.5-8.7%; P<0.00001) for each additional 10 g per day intake of alcohol",
    "58,515 women with breast cancer and 95,067",
    "breast (12%, 95% CI = 9% to 14%, Ptrend < .001)",
    "A total of 1,280,296 middle-aged women",
    "the risk increased by 10.5% (RR = 1.10, 95%CI = 1.08-1.13) in total alcohol",
    "22 cohort studies and 45,350 breast cancer cases",
    "light RR 1.13 (95%CI 1.05-1.23; p = 0.002), intermediate RR 1.28 (95%CI 1.18-1.39; p < 0.001)",
    "heavy consumption RR 1.52 (95%CI 1.38-1.67",
    "1.61 for breast cancer",
]:
    assert c in ab, c

tr = t[(t.study == "CGHFBC 2002") & (t.exposure == "trend")].iloc[0]
cats = t[(t.study == "CGHFBC 2002") & (t.exposure != "trend")].reset_index(drop=True)
BASE = 8.8
PUB = [8.8, 9.4, 10.1, 10.8, 11.6, 12.4, 13.3]
d = np.arange(0, 7)
rep = BASE * (1 + tr.value / 100) ** d
assert all(round(a, 1) == b for a, b in zip(rep, PUB))      # paper's series reproduced from the 7.1% trend
lo_band = BASE * (1 + tr.lo / 100) ** d
hi_band = BASE * (1 + tr.hi / 100) ** d
cats["drinks"] = [4.0, 5.7]                                   # 35-44 g/day midpoint; >=45 g/day mean 57 g
cats["abs"], cats["abs_lo"], cats["abs_hi"] = BASE * cats.value, BASE * cats.lo, BASE * cats.hi

print(f"CGHFBC 2002 (53 studies, 58,515 cases, 95,067 controls): +{tr.value}% relative risk per 10 g/day "
      f"(95% CI {tr.lo}-{tr.hi})")
for _, r in cats.iterrows():
    print(f"  {r.exposure}: RR {r.value:.2f} ({r.lo:.2f}-{r.hi:.2f}); on the absolute scale {r['abs']:.1f} per 100 "
          f"({r.abs_lo:.1f}-{r.abs_hi:.1f}), derived")
print("Cumulative breast cancer incidence by age 80 per 100 women, by drinks (10 g) a day, reproduced from 8.8 x 1.071^d:")
for k in d:
    print(f"  {k} drinks: {rep[k]:.1f} (band {lo_band[k]:.1f}-{hi_band[k]:.1f}, derived)")
print(f"  extra per daily drink at 1 drink: {rep[1] - rep[0]:.1f} per 100; 2 drinks vs none {rep[2] - rep[0]:.1f}; "
      f"4 drinks vs none {rep[4] - rep[0]:.1f}")
for _, r in t[(t.exposure == "trend")].iterrows():
    print(f"{r.study} ({r.design}): +{r.value:g}% per 10 g/day ({r.lo:g}-{r.hi:g})")

# ---------------------------------------------------------------- figure ----
fig = px.plate(12, 16.4)
px.masthead(fig, DATE, NO)
y = px.headline(
    fig, "Health · Alcohol and breast cancer",
    "Breast cancer risk rises about\n*7% per daily drink*",
    f"In 53 studies, each 10 g of alcohol a day went with a {tr.value}% higher relative risk of breast cancer. At rich-country\n"
    f"rates around 1990, the estimated chance of it by age 80 rose from {rep[0]:.1f} in 100 non-drinkers to {rep[4]:.1f} at four drinks a day.",
    size=50,
)
y = px.evidence(fig, y - 0.022, [
    ("Study", "Pooled individual data from\n53 case-control and cohort studies"),
    ("Sample", "58,515 women with breast cancer,\n95,067 without, mostly rich countries"),
    ("Source", "Collaborative Group\nBr J Cancer, 2002"),
    ("Consistent with", "Million Women Study 2009 · Sun\n2020 (22 cohorts) · IARC Group 1"),
], widths=[0.26, 0.29, 0.17, 0.28])

# --- 01: absolute risk by drinks a day ------------------------------------------------
top1 = y - 0.07
h1 = 0.23
ax = fig.add_axes([px.LEFT, top1 - h1, px.WIDTH - 0.17, h1])
xs = np.linspace(0, 6, 61)
ax.fill_between(xs, BASE * (1 + tr.lo / 100) ** xs, BASE * (1 + tr.hi / 100) ** xs, color=SIGNAL, alpha=0.16, lw=0,
                zorder=1)
ax.plot(xs, BASE * (1 + tr.value / 100) ** xs, color=SIGNAL, lw=2, zorder=3)
ax.scatter(d, rep, s=44, color=SIGNAL, edgecolor=PAPER, lw=0.8, zorder=4)
for k in d:
    if k == 6:
        ax.text(k + 0.14, rep[k], f"{PUB[k]:.1f}", ha="left", va="center", fontsize=11, family=px.MONO, color=SIGNAL)
        continue
    side = k == 4
    ax.text(k - (0.14 if side else 0), rep[k] + (0.3 if side else 0.42), f"{PUB[k]:.1f}",
            ha="right" if side else "center", va="bottom", fontsize=11, family=px.MONO,
            color=INK if k == 0 else SIGNAL)
for _, r in cats.iterrows():
    ax.plot([r.drinks, r.drinks], [r.abs_lo, r.abs_hi], color=INK_2, lw=1.2, zorder=2)
    ax.scatter([r.drinks + 0], [r["abs"]], s=46, marker="D", color=PAPER, edgecolor=INK_2, lw=1.2, zorder=2.5)
r0 = cats.iloc[1]
ax.annotate("Measured groups: 35–44 g and\n45 g or more a day (95% CI)", (r0.drinks + 0.06, r0.abs_lo + 0.1),
            xytext=(4.45, 8.15), fontsize=9.5, color=INK_2, ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=INK_3, lw=0.8))
ax.text(1.6, 12.7, f"Fitted trend, +{tr.value}% per drink\nband: 95% CI {tr.lo}–{tr.hi}%", fontsize=10, color=SIGNAL,
        va="center", ha="left")
ax.text(0.12, 8.0, "Non-drinkers", fontsize=9.5, color=INK, va="center", ha="left")
ax.set_xlim(-0.4, 6.6)
ax.set_ylim(7.4, 14.6)
ax.set_xticks(d)
ax.set_xticklabels(["None", "1", "2", "3", "4", "5", "6"])
ax.set_yticks([8, 9, 10, 11, 12, 13, 14])
ax.grid(axis="y")
ax.set_xlabel("Drinks a day (one drink = 10 g of alcohol)")
ax.set_ylabel("Women per 100 with breast\ncancer by age 80")
px.mono_ticks(ax)
px.panel(ax, 1, "Chance of breast cancer by age 80, by alcohol drunk each day",
         "Paper's estimates for rich countries around 1990. Band and measured groups placed on this scale here.", pad=0.55)

# --- 02: per-drink estimates from three sources -----------------------------------------
top2 = top1 - h1 - 0.12
h2 = 0.13
ax2 = fig.add_axes([px.LEFT + 0.3, top2 - h2, px.WIDTH - 0.3 - 0.2, h2])
rows = [("Collaborative Group 2002\n53 studies, 58,515 cases", "CGHFBC 2002", SIGNAL),
        ("Million Women Study 2009\n1.28 million UK women", "Allen 2009", INDIGO),
        ("Sun et al. 2020, meta-analysis\nof 22 cohort studies", "Sun 2020", INDIGO)]
for i, (lab, key, col) in enumerate(rows):
    r = t[(t.study == key) & (t.exposure == "trend")].iloc[0]
    yy = len(rows) - 1 - i
    ax2.plot([r.lo, r.hi], [yy, yy], color=col, lw=2, zorder=2, solid_capstyle="round")
    ax2.scatter([r.value], [yy], s=70, marker="s", color=col, edgecolor=PAPER, lw=0.8, zorder=3)
    ax2.text(r.hi + 0.5, yy, f"+{r.value:g}%  ({r.lo:g}–{r.hi:g})", va="center", fontsize=11, family=px.MONO, color=col)
    ax2.text(-0.02, yy, lab, transform=ax2.get_yaxis_transform(), ha="right", va="center", fontsize=10.5, color=INK,
             linespacing=1.25)
ax2.axvline(0, color=INK, lw=0.8)
ax2.set_xlim(0, 20)
ax2.set_ylim(-0.6, len(rows) - 0.4)
ax2.set_yticks([])
ax2.set_xticks([0, 5, 10, 15, 20])
ax2.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"+{v:.0f}%" if v else "0"))
ax2.grid(axis="x")
ax2.set_xlabel("Higher relative risk of breast cancer per 10 g of alcohol a day (95% CI)")
px.mono_ticks(ax2)
hdr = fig.add_axes([px.LEFT, top2 - h2, 0.01, h2])
hdr.axis("off")
px.panel(hdr, 2, "Later studies found similar or larger rises per drink",
         "Each line is a separate analysis. Percent rise in relative risk per 10 g of alcohol a day, with 95% CI.", pad=0.55)

px.footer(fig,
          "DATA  Collaborative Group on Hormonal Factors in Breast Cancer, Br J Cancer 87:1234 (2002); Allen et al., JNCI 101:296\n"
          "      (2009); Sun et al., Alcohol Alcohol 55:246 (2020). Values transcribed from the text; 8.8 to 13.3 reproduced from 7.1%.\n"
          "NOTE  Observational studies of self-reported drinking. A UK unit is 8 g and a US standard drink 14 g of alcohol.",
          NO)
px.save(fig, HERE)
print("saved")

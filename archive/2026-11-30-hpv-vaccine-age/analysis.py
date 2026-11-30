"""2026-11-30: HPV vaccine cuts cervical cancer most when given young.

Finding (moderator): the reduction in cervical cancer after HPV vaccination
depends on age at vaccination. In England, rates were 87% lower in women
offered the vaccine at 12-13, 62% at 14-16 and 34% at 16-18 (Falcaro et al.,
Lancet 2021). Registry studies in Sweden and Denmark show the same gradient.

Data: values transcribed from the abstracts (data/transcribed.csv), each
asserted against the saved text. Incidence rate ratios are shown as percentage
reductions (1 - IRR) so all studies share one axis.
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
DATE = "2026-11-30"

# ---------------------------------------------------------------- data ------
t = pd.read_csv(HERE / "data/transcribed.csv")
txt = re.sub(r"\s+", " ", (HERE / "data/pubmed_abstracts.txt").read_text())
for c in [
    "34% (95% CI 25-41) for age 16-18 years (school year 12-13), 62% (52-71) for age 14-16 years (school year 10-11), "
    "and 87% (72-94) for age 12-13 years (school year 8)",
    "39% (95% CI 36-41) for those offered at age 16-18 years, 75% (72-77) for age 14-16 years, and 97% (96-98) for age 12-13 years",
    "13·7 million-years of follow-up",
    "0.12 (95% CI, 0.00 to 0.34) among women who had been vaccinated before the age of 17 years and 0.47 (95% CI, 0.27 to "
    "0.75) among women who had been vaccinated at the age of 17 to 30 years",
    "1,672,983 girls and women",
    "the IRRs of cervical cancer were 0.14 (95% CI = 0.04 to 0.53) and 0.32 (95% CI = 0.08 to 1.28)",
    "(IRR = 1.19, 95% CI = 0.80 to 1.79)",
    "The cohort comprised 867 689 women",
    "No cases of invasive cancer were recorded in women immunized at 12 or 13 years of age",
    "83.9% (95% confidence interval (CI) 63.8% to 92.8%)",
]:
    assert c in txt, c

eng = t[(t.study == "Falcaro 2021")]
cc = eng[eng.outcome == "cervical cancer"].set_index("age_group")
cin = eng[eng.outcome == "CIN3"].set_index("age_group")
irr = t[t.measure == "incidence rate ratio"].copy()
irr["red"], irr["red_lo"], irr["red_hi"] = (1 - irr.value) * 100, (1 - irr.hi) * 100, (1 - irr.lo) * 100

print("England (Falcaro 2021, 13.7 million woman-years aged 20-29): reduction in cervical cancer by age offered:")
for a in ("12-13", "14-16", "16-18"):
    print(f"  {a}: cancer {cc.loc[a, 'value']:.0f}% ({cc.loc[a, 'lo']:.0f}-{cc.loc[a, 'hi']:.0f}); CIN3 {cin.loc[a, 'value']:.0f}% "
          f"({cin.loc[a, 'lo']:.0f}-{cin.loc[a, 'hi']:.0f})")
for _, r in irr.iterrows():
    print(f"{r.country} ({r.study}), vaccinated {r.age_group}: IRR {r.value:.2f} ({r.lo:.2f}-{r.hi:.2f}) = "
          f"{r.red:.0f}% reduction ({r.red_lo:.0f} to {r.red_hi:.0f})")
print("Scotland (Palmer 2024): no invasive cancers in women vaccinated at 12-13; England 2024 update: 83.9% (63.8-92.8)")

# ---------------------------------------------------------------- figure ----
fig = px.plate(12, 16.4)
px.masthead(fig, DATE, NO)
y = px.headline(
    fig, "Health · HPV vaccination",
    "HPV vaccine cuts cervical cancer\nmost *when given young*",
    f"In England, cervical cancer rates were {cc.loc['12-13', 'value']:.0f}% lower in young women offered the vaccine at 12 to 13,\n"
    f"{cc.loc['14-16', 'value']:.0f}% lower at 14 to 16 and {cc.loc['16-18', 'value']:.0f}% lower at 16 to 18. Sweden and Denmark show the same gradient.",
    size=50,
)
y = px.evidence(fig, y - 0.022, [
    ("Study", "National cancer registries, cohorts\noffered the vaccine vs earlier ones"),
    ("Sample", "England: 13.7 million woman-\nyears, women aged 20–29"),
    ("Source", "Falcaro et al.\nLancet, 2021"),
    ("Consistent with", "Lei et al. 2020 (Sweden) · Kjaer\net al. 2021 (Denmark) · Palmer 2024"),
], widths=[0.27, 0.27, 0.17, 0.29])

# --- 01: England, cancer and CIN3 by age offered ----------------------------------
top1 = y - 0.07
h1 = 0.2
ax = fig.add_axes([px.LEFT + 0.2, top1 - h1, px.WIDTH - 0.2 - 0.17, h1])
ages = ["12-13", "14-16", "16-18"]
for i, a in enumerate(ages):
    yy = len(ages) - 1 - i
    for df, dy, col, lab in ((cc, 0.17, SIGNAL, "Cervical cancer"), (cin, -0.17, TAUPE, "Grade 3 precancer (CIN3)")):
        r = df.loc[a]
        ax.barh(yy + dy, r.value, height=0.3, color=col, zorder=2)
        ax.plot([r.lo, r.hi], [yy + dy] * 2, color=INK, lw=1, zorder=3)
        ax.text(r.hi + 1.5, yy + dy, f"{r.value:.0f}%", va="center", fontsize=11 if col == SIGNAL else 9.5,
                family=px.MONO, color=SIGNAL if col == SIGNAL else INK_2)
    ax.text(-0.02, yy, f"Offered at {a.replace('-', '–')}", transform=ax.get_yaxis_transform(), ha="right",
            va="center", fontsize=11, color=INK)
ax.text(2, 2.62, "Cervical cancer", color=SIGNAL, fontsize=9.5, va="bottom", weight="semibold")
ax.text(30, 2.62, "Grade 3 precancer (CIN3)", color=INK_2, fontsize=9.5, va="bottom")
ax.set_xlim(0, 110)
ax.set_ylim(-0.55, 2.95)
ax.set_yticks([])
ax.set_xticks([0, 25, 50, 75, 100])
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}%"))
ax.grid(axis="x")
ax.set_xlabel("Reduction in rate vs unvaccinated earlier cohorts (95% CI)")
px.mono_ticks(ax)
hdr = fig.add_axes([px.LEFT, top1 - h1, 0.01, h1])
hdr.axis("off")
px.panel(hdr, 1, "England: reduction by age when the vaccine was offered",
         "Women aged 20 to 29, 2006 to mid-2019. Offer at 12–13 was routine; older ages were catch-up, with lower uptake.",
         pad=0.55)

# --- 02: Sweden and Denmark --------------------------------------------------------
top2 = top1 - h1 - 0.12
h2 = 0.2
ax2 = fig.add_axes([px.LEFT + 0.2, top2 - h2, px.WIDTH - 0.2 - 0.17, h2])
order = [("Sweden", "under 17"), ("Sweden", "17-30"), ("Denmark", "16 or under"), ("Denmark", "17-19"),
         ("Denmark", "20-30")]
young = {("Sweden", "under 17"), ("Denmark", "16 or under")}
for i, (c, a) in enumerate(order):
    yy = len(order) - 1 - i - (0.4 if c == "Denmark" else 0)
    r = irr[(irr.country == c) & (irr.age_group == a)].iloc[0]
    col = SIGNAL if (c, a) in young else TAUPE
    lo, hi = max(r.red_lo, -60), r.red_hi
    ax2.plot([lo, hi], [yy, yy], color=col if col == SIGNAL else INK_2, lw=2, zorder=3, solid_capstyle="round")
    if r.red_lo < -60:
        ax2.annotate("", xy=(-62, yy), xytext=(-55, yy), arrowprops=dict(arrowstyle="-|>", color=INK_2, lw=1.2))
    ax2.scatter([r.red], [yy], s=70, marker="s", color=col, edgecolor=PAPER, lw=0.8, zorder=4)
    ax2.text(103, yy, f"{r.red:.0f}%  ({r.red_lo:.0f} to {r.red_hi:.0f})", fontsize=9.5, family=px.MONO,
             color=SIGNAL if col == SIGNAL else INK_2, va="center")
    ax2.text(-0.02, yy, f"{c}, vaccinated {a.replace('-', '–')}", transform=ax2.get_yaxis_transform(), ha="right",
             va="center", fontsize=10.5, color=INK)
ax2.axvline(0, color=INK, lw=0.8)
ax2.set_xlim(-62, 100)
ax2.set_ylim(-0.95, 4.6)
ax2.set_yticks([])
ax2.set_xticks([-50, -25, 0, 25, 50, 75, 100])
ax2.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}%"))
ax2.grid(axis="x")
ax2.set_xlabel("Reduction in cervical cancer rate, vaccinated vs unvaccinated women (1 − rate ratio, 95% CI)")
px.mono_ticks(ax2)
hdr2 = fig.add_axes([px.LEFT, top2 - h2, 0.01, h2])
hdr2.axis("off")
px.panel(hdr2, 2, "Sweden and Denmark: the same gradient in national registries",
         "Vaccinated vs unvaccinated women, adjusted. Quadrivalent vaccine in Sweden. Arrow: interval runs below −60%.", pad=0.55)

px.footer(fig,
          "DATA  Falcaro et al., Lancet 398:2084 (2021); Lei et al., NEJM 383:1340 (2020); Kjaer et al., JNCI 113:1329 (2021).\n"
          "      Values transcribed from the abstracts. Rate ratios converted to % reductions here (1 − IRR).\n"
          "NOTE  Observational registry studies. Older ages at vaccination also mean more chance of infection before it.",
          NO)
px.save(fig, HERE)
print("saved")

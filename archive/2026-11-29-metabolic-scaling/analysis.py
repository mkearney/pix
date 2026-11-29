"""2026-11-29: Bigger mammals burn less energy per gram.

Finding (dose-response): across mammals, basal metabolic rate rises with
body mass, but more slowly than mass itself, so the energy each gram of body
burns falls as animals get bigger. In 422 mammal species in AnAge the fitted
exponent is 0.71 (between the 2/3 and 3/4 argued over in the literature), and
birds show the same pattern.

Data: AnAge Build 15 (data/anage_metabolic.csv). The fit is checked against
the published range of mammalian exponents.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from pix import style as px  # noqa: E402
from pix.style import INDIGO, INK, INK_2, INK_3, PAPER, PAPER_2, SIGNAL, TAUPE  # noqa: E402

NO = px.issue_number(HERE)
DATE = "2026-11-29"

# ---------------------------------------------------------------- data ------
d = pd.read_csv(HERE / "data/anage_metabolic.csv")
d["kg"] = d["Body mass (g)"] / 1000
d["W"] = d["Metabolic rate (W)"]
d["w_per_kg"] = d.W / d.kg
txt = re.sub(r"\s+", " ", (HERE / "data/pubmed_abstracts.txt").read_text())
assert "619 species from 19 mammalian orders show that BMR proportional, variant M(2/3)" in txt
assert "arguments for and against geometric (b = 2/3) and quarter-power (b = 3/4) scaling" in txt
assert "body mass (accounting for 96.8% of its variation)" in txt
assert "has convex curvature on a logarithmic scale" in txt


def fit(x: pd.DataFrame) -> dict:
    X, Y = np.log10(x.kg.values), np.log10(x.W.values)
    (b, a), cov = np.polyfit(X, Y, 1, cov=True)
    se = np.sqrt(cov[0, 0])
    r2 = np.corrcoef(X, Y)[0, 1] ** 2
    return dict(b=b, a=a, lo=b - 1.96 * se, hi=b + 1.96 * se, r2=r2, n=len(x))


mam = d[d.Class == "Mammalia"]
bird = d[d.Class == "Aves"]
fm, fb = fit(mam), fit(bird)
assert 2 / 3 - 0.01 <= fm["b"] <= 3 / 4 + 0.01            # inside the debated 2/3 to 3/4 range
assert fm["hi"] < 1 and fb["hi"] < 1                       # clearly below proportional scaling

ex = {"White-toothed pygmy shrew": "Etruscan shrew", "Deer mouse": "Deer mouse", "Human": "Human",
      "Asiatic elephant": "Asian elephant"}
exr = mam[mam["Common name"].isin(ex)].set_index("Common name")
shrew, eleph = exr.loc["White-toothed pygmy shrew"], exr.loc["Asiatic elephant"]
fold_obs = shrew.w_per_kg / eleph.w_per_kg
span = np.log10(mam.kg.max() / mam.kg.min())
fold_fit = 10 ** (span * (1 - fm["b"]))

print(f"AnAge Build 15: {len(d)} species with metabolic rate; mammals {fm['n']}, birds {fb['n']}")
print(f"mammals: exponent {fm['b']:.2f} (95% CI {fm['lo']:.2f}-{fm['hi']:.2f}), R2 {fm['r2']:.2f}; "
      f"mass {mam.kg.min() * 1000:g} g to {mam.kg.max():,.0f} kg ({span:.1f} orders of magnitude)")
print(f"birds: exponent {fb['b']:.2f} (95% CI {fb['lo']:.2f}-{fb['hi']:.2f}), R2 {fb['r2']:.2f}")
for k, v in ex.items():
    r = exr.loc[k]
    print(f"  {v}: {r.kg * 1000:,.1f} g, {r.W:,.3f} W, {r.w_per_kg:.2f} W/kg")
print(f"per-kg rate, Etruscan shrew vs Asian elephant: {fold_obs:.0f}x observed; fitted line over the same span: "
      f"{fold_fit:.0f}x")

# ---------------------------------------------------------------- figure ----
fig = px.plate(12, 17.2)
px.masthead(fig, DATE, NO)
y = px.headline(
    fig, "Biology · Body size and energy",
    "Bigger mammals burn\nless energy *per gram*",
    f"Across {fm['n']} mammal species, basal metabolic rate rose with body mass to the power {fm['b']:.2f}, more slowly than\n"
    f"mass itself. A kilogram of Etruscan shrew burns {fold_obs:.0f} times the energy of a kilogram of Asian elephant.",
    size=50,
)
y = px.evidence(fig, y - 0.022, [
    ("Study", "Scaling fit across species\n(log-log regression)"),
    ("Sample", f"{fm['n']} mammals, 2.4 g to 3.7 t;\n{fb['n']} birds (AnAge database)"),
    ("Source", "AnAge Build 15\n(de Magalhães et al. 2024)"),
    ("Consistent with", "White & Seymour 2003 · McNab 2008\nKolokotrones 2010 · Genoud 2018"),
], widths=[0.24, 0.28, 0.20, 0.28])

# --- 01: metabolic rate vs mass -----------------------------------------------------
top1 = y - 0.07
h1 = 0.25
ax = fig.add_axes([px.LEFT, top1 - h1, px.WIDTH - 0.12, h1])
xs = np.logspace(np.log10(mam.kg.min()), np.log10(mam.kg.max()), 50)
ax.scatter(mam.kg, mam.W, s=14, color=SIGNAL, alpha=0.55, edgecolor="none", zorder=3)
ax.plot(xs, 10 ** fm["a"] * xs ** fm["b"], color=INK, lw=1.6, zorder=4)
x0 = mam.kg.min()
ax.plot(xs, 10 ** fm["a"] * x0 ** fm["b"] * (xs / x0), color=INK_3, lw=1, ls=(0, (4, 3)), zorder=2)
xp = 3.0
yp = 10 ** fm["a"] * x0 ** fm["b"] * (xp / x0)
ax.text(xp, yp * 1.6, "If rate rose in proportion to mass", fontsize=9.5, color=INK_3, ha="center", va="bottom",
        rotation=0)
ax.text(300, 10 ** fm["a"] * 300 ** fm["b"] / 3.5, f"Fitted: mass to the power {fm['b']:.2f}\n(95% CI {fm['lo']:.2f}–{fm['hi']:.2f})",
        fontsize=10, color=INK, ha="left", va="top")
for k, v in ex.items():
    r = exr.loc[k]
    ax.scatter([r.kg], [r.W], s=40, color=SIGNAL, edgecolor=INK, lw=0.8, zorder=5)
    off, ha = ((8, -12), "left") if v == "Etruscan shrew" else ((-6, 7), "right")
    ax.annotate(v, (r.kg, r.W), xytext=off, textcoords="offset points", fontsize=9.5, color=INK, ha=ha)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(1.5e-3, 1e4)
ax.set_ylim(0.01, 1e5)
ax.xaxis.set_major_locator(FixedLocator([1e-3, 1e-2, 1e-1, 1, 10, 100, 1000, 1e4]))
ax.xaxis.set_minor_locator(NullLocator())
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v * 1000:g} g" if v < 1 else f"{v:,.0f} kg"))
ax.yaxis.set_major_locator(FixedLocator([0.01, 0.1, 1, 10, 100, 1000, 1e4, 1e5]))
ax.yaxis.set_minor_locator(NullLocator())
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,g} W"))
ax.grid(axis="y")
ax.set_xlabel("Body mass (log scale)")
ax.set_ylabel("Basal metabolic rate, watts (log)")
px.mono_ticks(ax)
px.panel(ax, 1, f"Basal metabolic rate against body mass, {fm['n']} mammal species",
         "One dot per species. The fitted line is less steep than the proportional one.", pad=0.55)

# --- 02: per-kg rate, mammals and birds ---------------------------------------------
top2 = top1 - h1 - 0.11
h2 = 0.16
ax2 = fig.add_axes([px.LEFT, top2 - h2, px.WIDTH - 0.12, h2])
ax2.scatter(bird.kg, bird.w_per_kg, s=12, color=INDIGO, alpha=0.45, edgecolor="none", zorder=2)
ax2.scatter(mam.kg, mam.w_per_kg, s=12, color=SIGNAL, alpha=0.45, edgecolor="none", zorder=3)
xb = np.logspace(np.log10(bird.kg.min()), np.log10(bird.kg.max()), 30)
ax2.plot(xb, 10 ** fb["a"] * xb ** (fb["b"] - 1), color=INDIGO, lw=1.6, zorder=4)
ax2.plot(xs, 10 ** fm["a"] * xs ** (fm["b"] - 1), color=INK, lw=1.6, zorder=4)
ax2.text(0.25, 60, f"Birds, {fb['n']} species:\nmass to the power {fb['b']:.2f}", color=INDIGO, fontsize=9.5, va="top")
ax2.text(250, 0.3, f"Mammals:\nmass to the power {fm['b']:.2f}", color=INK, fontsize=9.5, va="top")
for k in ("White-toothed pygmy shrew", "Asiatic elephant"):
    r = exr.loc[k]
    ax2.scatter([r.kg], [r.w_per_kg], s=40, color=SIGNAL, edgecolor=INK, lw=0.8, zorder=5)
    off, ha = ((8, 14), "left") if k.startswith("White") else ((-8, 12), "right")
    ax2.annotate(f"{ex[k]} {r.w_per_kg:.1f} W/kg", (r.kg, r.w_per_kg), xytext=off, textcoords="offset points",
                 fontsize=9.5, color=INK, ha=ha, va="center")
ax2.set_xscale("log")
ax2.set_yscale("log")
ax2.set_xlim(1.5e-3, 1e4)
ax2.set_ylim(0.12, 150)
ax2.xaxis.set_major_locator(FixedLocator([1e-3, 1e-2, 1e-1, 1, 10, 100, 1000, 1e4]))
ax2.xaxis.set_minor_locator(NullLocator())
ax2.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v * 1000:g} g" if v < 1 else f"{v:,.0f} kg"))
ax2.yaxis.set_major_locator(FixedLocator([0.3, 1, 3, 10, 30, 100]))
ax2.yaxis.set_minor_locator(NullLocator())
ax2.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
ax2.grid(axis="y")
ax2.set_xlabel("Body mass (log scale)")
ax2.set_ylabel("Watts per kg (log)")
px.mono_ticks(ax2)
px.panel(ax2, 2, "Energy burned per kilogram of body, mammals and birds",
         "The same data divided by mass. Birds show the same decline. The slight upward curve leaves both extremes above the line.", pad=0.55)

px.footer(fig,
          "DATA  AnAge Build 15 (genomics.senescence.info), species with a basal metabolic rate and the mass it was measured at.\n"
          "      Least-squares fit of log rate on log mass; CIs treat species as independent and ignore shared ancestry.\n"
          "NOTE  The exact exponent (2/3, 3/4 or a curve) is still argued over. That rate rises more slowly than mass is not.",
          NO)
px.save(fig, HERE)
print("saved")

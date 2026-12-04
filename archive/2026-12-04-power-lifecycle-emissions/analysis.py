"""2026-12-04: Wind and nuclear emit under 2% of coal's CO2.

Finding (comparison): counting the whole life cycle (building the plant, mining
and transporting fuel, running it and taking it down), a kilowatt-hour from
coal emits a median 820 g of CO2-equivalent, from gas 490 g, from solar PV 41
to 48 g, and from nuclear 12 g and onshore wind 11 g (IPCC AR5 WGIII Annex III,
Table A.III.2, 2014). Systematic reviews of 27 to 53 studies per technology
(NREL harmonisation, Journal of Industrial Ecology 2012) find the same medians,
and IPCC AR6 (2022) finds newer solar PV lower still.

Data: the IPCC table is parsed from the saved text of the report and checked
cell by cell against values typed from it. Ratios to coal are computed here.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from pix import style as px  # noqa: E402
from pix.style import INDIGO, INK, INK_2, INK_3, OCHRE, PAPER, PAPER_2, SAGE, SIGNAL, TAUPE  # noqa: E402

NO = px.issue_number(HERE)
DATE = "2026-12-04"

# ---------------------------------------------------------------- data ------
tab = (HERE / "data/ipcc_ar5_annex3_tableA3-2.txt").read_text()
ar6 = re.sub(r"\s+", " ", (HERE / "data/ipcc_ar6_wg3_ch6_excerpt.txt").read_text())
nrel = re.sub(r"\s+", " ", (HERE / "data/nrel_harmonization_abstracts.txt").read_text())
import pandas as pd  # noqa: E402
un = pd.read_csv(HERE / "data/owid_unece2021_lifecycle.csv").set_index("entity").ghg_emissions
assert (un["Coal"], un["Gas"], un["Nuclear"], un["Onshore wind"], un["Offshore wind"]) == (970, 439, 5.6, 11, 17)

NUM = r"([\d.]+)"
TRIPLE = rf"{NUM} / {NUM} / {NUM}"


def row(label: str) -> dict:
    line = next(ln for ln in tab.splitlines() if ln.strip().startswith(label))
    trip = re.findall(TRIPLE, line)
    life = [float(v) for v in trip[-1]]                       # lifecycle column is the last triple
    rest = re.sub(TRIPLE, "", line[len(line) - len(line.lstrip()) + len(label):]).split()
    direct = float(trip[0][1]) if len(trip) == 2 else float(rest[0])
    infra, methane = float(rest[-3]), float(rest[-1])
    return dict(lo=life[0], med=life[1], hi=life[2], direct=direct, infra=infra, methane=methane)


TECH = [  # (label in table, label on chart, colour)
    ("Coal — PC", "Coal", INK),
    ("Gas — Combined Cycle", "Gas, combined cycle", INK_2),
    ("Solar PV — utility", "Solar PV, utility", OCHRE),
    ("Solar PV — rooftop", "Solar PV, rooftop", OCHRE),
    ("Geothermal", "Geothermal", TAUPE),
    ("Concentrated Solar Power", "Solar thermal (CSP)", OCHRE),
    ("Hydropower", "Hydropower", INDIGO),
    ("Nuclear", "Nuclear", SIGNAL),
    ("Wind offshore", "Wind, offshore", SAGE),
    ("Wind onshore", "Wind, onshore", SAGE),
]
d = {lab: row(lab) for lab, _, _ in TECH}
TYPED = {  # lifecycle min / median / max and direct, infrastructure, methane, typed from the table
    "Coal — PC": (740, 820, 910, 760, 9.6, 47), "Gas — Combined Cycle": (410, 490, 650, 370, 1.6, 91),
    "Solar PV — utility": (18, 48, 180, 0, 66, 0), "Solar PV — rooftop": (26, 41, 60, 0, 42, 0),
    "Geothermal": (6.0, 38, 79, 0, 45, 0), "Concentrated Solar Power": (8.8, 27, 63, 0, 29, 0),
    "Hydropower": (1.0, 24, 2200, 0, 19, 88), "Nuclear": (3.7, 12, 110, 0, 18, 0),
    "Wind offshore": (8.0, 12, 35, 0, 17, 0), "Wind onshore": (7.0, 11, 56, 0, 15, 0),
}
for k, v in TYPED.items():
    r = d[k]
    assert (r["lo"], r["med"], r["hi"], r["direct"], r["infra"], r["methane"]) == v, (k, r, v)
for c in ["median, interquartile range (IQR), and range for the pool of LWR life cycle GHG emission estimates were 13, 23, "
          "and 220", "the same statistics were 12, 17, and 110 g CO 2 ‐eq/kWh",
          "while the median remained relatively constant (11 g CO 2 ‐eq/kWh)",
          "yielded 53 that reported 164 estimates", "median = 1,001", "27 that reported 99 independent estimates",
          "49 references provided 126 estimates"]:
    assert c in nrel, c
assert "solar PVs produce far less CO2 per unit of electricity than fossil generation" in ar6
assert "including a range of 18–60 gCO2 kWh–1" in ar6

coal = d["Coal — PC"]["med"]
ratio = {k: d[k]["med"] / coal for k in d}
for lab, name, _ in TECH:
    r = d[lab]
    print(f"{name:22s} median {r['med']:>6g} g CO2-eq/kWh (range {r['lo']:g}-{r['hi']:g}); {ratio[lab]:.1%} of coal; "
          f"coal is {coal / r['med']:.0f}x")
print("Typical parts (direct / infrastructure and supply chain / methane), g/kWh:")
for lab in ["Coal — PC", "Gas — Combined Cycle", "Solar PV — utility", "Nuclear", "Wind onshore"]:
    r = d[lab]
    print(f"  {lab}: {r['direct']:g} / {r['infra']:g} / {r['methane']:g}")
print("NREL harmonised medians: nuclear 12 (99 estimates, 27 studies); wind 11 (126 estimates, 49 studies); "
      "coal published median 1,001 (164 estimates, 53 studies)")
print("IPCC AR6 (2022): cites recent solar PV estimates as low as 18-60 g/kWh (Wetzel and Borchers 2015)")
print(f"UNECE 2021 (via OWID): coal {un['Coal']:g}, gas {un['Gas']:g}, nuclear {un['Nuclear']:g} ({un['Nuclear']/un['Coal']:.1%} of coal), "
      f"onshore wind {un['Onshore wind']:g} ({un['Onshore wind']/un['Coal']:.1%}), offshore wind {un['Offshore wind']:g}, "
      f"solar PV {un.filter(like='Solar PV').min():g}-{un.filter(like='Solar PV').max():g} g/kWh")

# ---------------------------------------------------------------- figure ----
fig = px.plate(12, 16.6)
px.masthead(fig, DATE, NO)
nuc, wind, gas = d["Nuclear"]["med"], d["Wind onshore"]["med"], d["Gas — Combined Cycle"]["med"]
y = px.headline(
    fig, "Climate & energy · Electricity",
    "Wind and nuclear emit\nunder *2% of coal's CO2*",
    f"Counting the whole life cycle, from mining and building to running the plant, a kilowatt-hour from coal emits a median\n"
    f"{coal:.0f} g of CO2-equivalent and one from gas {gas:.0f} g. Solar power emits {d['Solar PV — rooftop']['med']:.0f} to "
    f"{d['Solar PV — utility']['med']:.0f} g, nuclear {nuc:.0f} g and onshore wind {wind:.0f} g.",
    size=50,
)
y = px.evidence(fig, y - 0.022, [
    ("Study", "Consensus review of life-cycle\nassessments, per kilowatt-hour"),
    ("Sample", "Published life-cycle studies;\nmodelled fossil supply chains"),
    ("Source", "IPCC AR5 WGIII\nAnnex III, 2014"),
    ("Consistent with", "UNECE 2021 life-cycle assessment\nNREL reviews, J Ind Ecol 2012"),
], widths=[0.26, 0.29, 0.17, 0.28])

# --- 01: ranges on a log scale -------------------------------------------------------
top1 = y - 0.07
h1 = 0.25
ax = fig.add_axes([px.LEFT + 0.2, top1 - h1, px.WIDTH - 0.2 - 0.17, h1])
n = len(TECH)
for i, (lab, name, col) in enumerate(TECH):
    r = d[lab]
    yy = n - 1 - i
    ax.plot([r["lo"], r["hi"]], [yy, yy], color=col, lw=2.2, alpha=0.45, solid_capstyle="round", zorder=2)
    ax.scatter([r["med"]], [yy], s=80, color=col, edgecolor=PAPER, lw=0.9, zorder=3)
    ax.text(1.02, yy, f"{r['med']:g}", transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=11,
            family=px.MONO, color=SIGNAL if lab in ("Nuclear", "Wind onshore") else INK)
    ax.text(-0.02, yy, name, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=10.5, color=INK)
ax.text(1.02, n - 0.35, "Median", transform=ax.get_yaxis_transform(), ha="left", va="bottom", fontsize=9.5, color=INK_2)
hy = n - 1 - [t[0] for t in TECH].index("Hydropower")
ax.text(d["Hydropower"]["hi"], hy - 0.3, "Up to 2,200: tropical reservoirs\nreleasing methane", fontsize=9, color=INK_2,
        ha="right", va="top", linespacing=1.15, zorder=4,
        bbox=dict(boxstyle="square,pad=0.15", fc=PAPER, ec="none"))
ax.axvline(coal, color=INK, lw=0.7, ls=(0, (3, 2)), zorder=1)
ax.set_xscale("log")
ax.set_xlim(0.8, 3000)
ax.set_ylim(-0.6, n - 0.2)
ax.set_yticks([])
ax.xaxis.set_major_locator(FixedLocator([1, 3, 10, 30, 100, 300, 1000, 3000]))
ax.xaxis.set_minor_locator(NullLocator())
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
ax.grid(axis="x")
ax.set_xlabel("Grams of CO2-equivalent per kilowatt-hour, whole life cycle (log scale)")
px.mono_ticks(ax)
hdr = fig.add_axes([px.LEFT, top1 - h1, 0.01, h1])
hdr.axis("off")
px.panel(hdr, 1, "Life-cycle emissions per kilowatt-hour, by source",
         "Dot: median. Line: range of estimates (coal and gas: 1st to 99th percentile of an IPCC model). Dashed: coal.", pad=0.55)

# --- 02: where the emissions come from ----------------------------------------------------
top2 = top1 - h1 - 0.11
h2 = 0.14
ax2 = fig.add_axes([px.LEFT + 0.2, top2 - h2, px.WIDTH - 0.2 - 0.17, h2])
parts = [("direct", "Burning fuel at the plant", INK), ("infra", "Building plants and other supplies", OCHRE),
         ("methane", "Methane leaks and emissions", INDIGO)]
show = [("Coal — PC", "Coal"), ("Gas — Combined Cycle", "Gas, combined cycle"), ("Solar PV — utility", "Solar PV, utility"),
        ("Nuclear", "Nuclear"), ("Wind onshore", "Wind, onshore")]
for i, (lab, name) in enumerate(show):
    r = d[lab]
    yy = len(show) - 1 - i
    left = 0
    for key, _, col in parts:
        if r[key]:
            ax2.barh(yy, r[key], left=left, height=0.6, color=col, zorder=2, edgecolor=PAPER, lw=0.5)
            left += r[key]
    lab_txt = " + ".join(f"{r[k]:g}" for k, _, _ in parts if r[k])
    ax2.text(left + 12, yy, lab_txt, va="center", fontsize=10, family=px.MONO, color=INK_2)
    ax2.text(-0.02, yy, name, transform=ax2.get_yaxis_transform(), ha="right", va="center", fontsize=10.5, color=INK)
lx = 560
for j, (key, txt, col) in enumerate(parts):
    ax2.add_patch(__import__("matplotlib").patches.Rectangle((lx, 1.84 - j * 0.55), 18, 0.32, color=col,
                                                             transform=ax2.transData, zorder=3))
    ax2.text(lx + 28, 2.0 - j * 0.55, txt, fontsize=9.5, color=INK, va="center")
ax2.set_xlim(0, 1000)
ax2.set_ylim(-0.6, len(show) - 0.4)
ax2.set_yticks([])
ax2.set_xticks([0, 200, 400, 600, 800, 1000])
ax2.grid(axis="x")
ax2.set_xlabel("Grams of CO2-equivalent per kilowatt-hour (typical values for each part)")
px.mono_ticks(ax2)
hdr2 = fig.add_axes([px.LEFT, top2 - h2, 0.01, h2])
hdr2.axis("off")
px.panel(hdr2, 2, "Burning the fuel is most of coal's and gas's footprint",
         "Typical values for each part from the same table, partly from other studies, so they do not add up to the medians.", pad=0.55)

px.footer(fig,
          "DATA  IPCC AR5 WGIII Annex III, Table A.III.2 (Schlömer et al. 2014); NREL harmonisation reviews, J Ind Ecol 16 (2012):\n"
          "      Warner & Heath (nuclear), Dolan & Heath (wind), Whitaker et al. (coal); IPCC AR6 WGIII ch. 6 (2022). Values from the table.\n"
          "NOTE  Mostly studies up to about 2012. UNECE 2021: nuclear 5.6 g, onshore wind 11 g, coal 970 g; AR6 cites newer solar as low as 18 g.",
          NO)
px.save(fig, HERE)
print("saved")

"""2026-12-01: Melting ice and warming oceans explain sea-level rise.

Finding (mechanism): global sea level has risen because land ice melts and
ocean water expands as it warms. Frederikse et al. (Nature 2020) showed that
the measured contributions (thermal expansion, glaciers, the Greenland and
Antarctic ice sheets, and land water storage) add up to the sea-level rise
seen in tide gauges since 1900, and that ice loss caused about twice as much
rise as thermal expansion.

Data: the paper's released ensemble (5,000 members with likelihood weights)
and annual series (Zenodo 3862995). Trends are least-squares slopes for each
member, summarised as likelihood-weighted medians and 5-95% ranges.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import netCDF4
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from pix import style as px  # noqa: E402
from pix.style import INDIGO, INK, INK_2, INK_3, OCHRE, PAPER, PAPER_2, SAGE, SIGNAL, TAUPE  # noqa: E402

NO = px.issue_number(HERE)
DATE = "2026-12-01"

# ---------------------------------------------------------------- data ------
abst = re.sub(r"\s+", " ", (HERE / "data/pubmed_abstract.txt").read_text())
spm = re.sub(r"\s+", " ", (HERE / "data/ipcc_ar6_wg1_spm_sea_level.txt").read_text())
assert "Ice-mass loss-predominantly from glaciers-has caused twice as much sea-level rise since 1900 as has thermal expansion" in abst
assert "is consistent with the trends and multidecadal variability in observed sea level" in abst
assert "Global mean sea level increased by 0.20 [0.15 to 0.25] m between 1901 and 2018" in spm
assert "Thermal expansion explained 50% of sea level rise during 1971–2018, while ice loss from glaciers contributed 22%, " \
       "ice sheets 20% and changes in land-water storage 8%" in spm

ds = netCDF4.Dataset(HERE / "data/GMSL_ensembles.nc")
yrs = ds["time"][:].astype(float)
w = ds["likelihood"][:].astype(float)
w /= w.sum()
comp = {k: ds[k][:].astype(float) for k in ["GMSL", "Steric", "Glaciers", "GrIS", "AIS", "TWS"]}
comp["Sum"] = comp["Steric"] + comp["Glaciers"] + comp["GrIS"] + comp["AIS"] + comp["TWS"]
comp["Ice"] = comp["Glaciers"] + comp["GrIS"] + comp["AIS"]


def wq(x, q):
    i = np.argsort(x)
    return float(np.interp(q, np.cumsum(w[i]), x[i]))


def trends(a, b):
    m = (yrs >= a) & (yrs <= b)
    X = np.vstack([yrs[m] - yrs[m].mean(), np.ones(m.sum())]).T
    out = {}
    for k, v in comp.items():
        s = np.linalg.lstsq(X, v[:, m].T, rcond=None)[0][0]
        out[k] = s
    return out


T = trends(1900, 2018)
summ = {k: (wq(v, 0.5), wq(v, 0.05), wq(v, 0.95)) for k, v in T.items()}
ratio = T["Ice"] / T["Steric"]
r_med, r_lo, r_hi = wq(ratio, 0.5), wq(ratio, 0.05), wq(ratio, 0.95)
assert abs(summ["GMSL"][0] - summ["Sum"][0]) < 0.1                 # budget closes
assert summ["Sum"][1] < summ["GMSL"][0] < summ["Sum"][2]
assert 1.6 < r_med < 3.0                                              # "twice as much" (abstract)

# Published Table 1 (1900-2018, 90% CI). The refit medians must match it.
t1 = pd.read_csv(HERE / "data/table1.csv").set_index("term")
tab = re.sub(r"\s+", " ", (HERE / "data/frederikse_2020_table1_excerpt.txt").read_text())
assert "Glaciers 0.70 [0.52, 0.89]" in tab and "Observed GMSL 1.56 [1.24, 1.89]" in tab
assert "Thermosteric 0.52 [0.34, 0.69]" in tab and "contributions 1.52 [1.20, 1.85]" in tab
key = {"GMSL": "Observed GMSL", "Sum": "Summed contributions", "Steric": "Thermosteric", "Glaciers": "Glaciers",
       "GrIS": "Greenland Ice Sheet", "AIS": "Antarctic Ice Sheet", "TWS": "TWS"}
pub = {k: tuple(t1.loc[v, ["value", "lo", "hi"]]) for k, v in key.items()}
for k in key:
    assert abs(summ[k][0] - pub[k][0]) <= 0.011, (k, summ[k][0], pub[k][0])   # reproduction of the medians
ice_pub = pub["Glaciers"][0] + pub["GrIS"][0] + pub["AIS"][0]
ratio_pub = ice_pub / pub["Steric"][0]

g = pd.read_excel(HERE / "data/global_basin_timeseries.xlsx", sheet_name="Global").rename(columns={"Unnamed: 0": "year"})
g = g.set_index("year")
rise = g.loc[2018, "Observed GMSL [mean]"] - g.loc[1900, "Observed GMSL [mean]"]
assert 150 <= rise <= 250                                             # IPCC: 0.20 [0.15 to 0.25] m, 1901-2018

# 1971-2018 shares, to compare with IPCC A.4.3
s71 = {k: float(np.sum(w * v)) for k, v in trends(1971, 2018).items()}
tot71 = s71["Steric"] + s71["Glaciers"] + s71["GrIS"] + s71["AIS"] + s71["TWS"]
shares71 = {"thermal": s71["Steric"] / tot71, "glaciers": s71["Glaciers"] / tot71,
            "ice sheets": (s71["GrIS"] + s71["AIS"]) / tot71, "land water": s71["TWS"] / tot71}

names = {"GMSL": "Observed sea level", "Sum": "Sum of contributions", "Steric": "Thermal expansion",
         "Glaciers": "Glaciers", "GrIS": "Greenland ice sheet", "AIS": "Antarctic ice sheet",
         "TWS": "Land water storage", "Ice": "All land ice"}
print("Frederikse et al. 2020, released ensemble (5,000 members), trends 1900-2018, mm/yr, median (5-95%):")
for k in ["GMSL", "Sum", "Ice", "Glaciers", "GrIS", "AIS", "Steric", "TWS"]:
    m, lo, hi = summ[k]
    print(f"  {names[k]}: {m:.2f} ({lo:.2f} to {hi:.2f})")
print("Published Table 1 (90% CI): " + "; ".join(f"{names[k]} {v[0]:.2f} ({v[1]:.2f} to {v[2]:.2f})" for k, v in pub.items()))
print(f"ensemble medians match Table 1 to within 0.01; land ice {ice_pub:.2f} = {ratio_pub:.1f} times thermal expansion "
      f"(ensemble median ratio {r_med:.1f})")
print(f"observed rise 1900-2018 (annual series means): {rise:.0f} mm")
print("1971-2018 shares from this dataset: " + ", ".join(f"{k} {v:.0%}" for k, v in shares71.items())
      + " (IPCC AR6: thermal 50%, glaciers 22%, ice sheets 20%, land water 8%)")

# ---------------------------------------------------------------- figure ----
fig = px.plate(12, 16.6)
px.masthead(fig, DATE, NO)
y = px.headline(
    fig, "Earth science · Sea level",
    "Melting ice and warming oceans\n*explain sea-level rise*",
    f"Since 1900 global sea level has risen about {rise / 10:.0f} cm. Adding up melting glaciers and ice sheets, water expanding as\n"
    f"the ocean warms, and changes in water stored on land gives {pub['Sum'][0]:.2f} mm a year, against {pub['GMSL'][0]:.2f} mm measured.",
    size=50,
)
y = px.evidence(fig, y - 0.022, [
    ("Study", "Sea-level budget: tide gauges vs\nindependently estimated causes"),
    ("Sample", "Global, 1900–2018,\n5,000-member ensemble"),
    ("Source", "Frederikse et al.\nNature, 2020"),
    ("Consistent with", "IPCC AR6 WG1 2021 (A.1.7, A.4.3)\nWCRP sea-level budget 2018"),
], widths=[0.29, 0.22, 0.18, 0.31])

# --- 01: observed vs sum -------------------------------------------------------------
top1 = y - 0.07
h1 = 0.22
ax = fig.add_axes([px.LEFT, top1 - h1, px.WIDTH - 0.14, h1])
yr = g.index.values
for col, colr, lab in (("Observed GMSL", TAUPE, None), ("Sum of contributors", SIGNAL, None)):
    base = g.loc[1900, f"{col} [mean]"]
    lo, mn, hi = (g[f"{col} [{q}]"] - base for q in ("lower", "mean", "upper"))
    ax.fill_between(yr, lo, hi, color=colr, alpha=0.22 if colr == SIGNAL else 0.35, lw=0, zorder=1)
    ax.plot(yr, mn, color=INK_2 if colr == TAUPE else SIGNAL, lw=1.4 if colr == TAUPE else 2.2, zorder=3)
ax.text(1975, 120, "Measured by tide gauges\n(grey band)", color=INK_2, fontsize=10, ha="right")
ax.text(1932, 70, "Sum of the estimated causes", color=SIGNAL, fontsize=10.5, weight="semibold", ha="right")
ax.set_xlim(1900, 2018)
ax.set_ylim(-40, 230)
ax.axhline(0, color=INK, lw=0.6)
ax.set_yticks([0, 50, 100, 150, 200])
ax.grid(axis="y")
ax.set_ylabel("mm since 1900")
px.mono_ticks(ax)
px.panel(ax, 1, "Global sea level since 1900: measured, and rebuilt from its causes",
         "Annual means with uncertainty bands, each set to zero in 1900.", pad=0.55)

# --- 02: contributions ----------------------------------------------------------------
top2 = top1 - h1 - 0.11
h2 = 0.2
ax2 = fig.add_axes([px.LEFT + 0.22, top2 - h2, px.WIDTH - 0.22 - 0.18, h2])
rows = [("Glaciers", SIGNAL), ("Steric", INDIGO), ("GrIS", SIGNAL), ("AIS", SIGNAL), ("TWS", TAUPE),
        ("Sum", INK), ("GMSL", INK_2)]
for i, (k, colr) in enumerate(rows):
    yy = len(rows) - 1 - i - (0.4 if k in ("Sum", "GMSL") else 0)
    m, lo, hi = pub[k]
    ax2.barh(yy, m, height=0.55, color=colr, alpha=1 if k not in ("GMSL",) else 0.5, zorder=2)
    ax2.plot([lo, hi], [yy, yy], color=INK, lw=1, zorder=3)
    ax2.text(max(hi, 0) + 0.04, yy, f"{m:+.2f}  ({lo:.2f} to {hi:.2f})", va="center", fontsize=9.5, family=px.MONO,
             color=INK_2)
    ax2.text(-0.02, yy, names[k], transform=ax2.get_yaxis_transform(), ha="right", va="center", fontsize=11,
             color=INK, weight="semibold" if k in ("Sum", "GMSL") else "normal")
ax2.axhline(len(rows) - 5.75, color=INK_3, lw=0.6, ls=(0, (2, 2)))
ax2.axvline(0, color=INK, lw=0.8)
ax2.set_xlim(-0.4, 2.5)
ax2.set_ylim(-1.0, len(rows) - 0.4)
ax2.set_yticks([])
ax2.set_xticks([0, 0.5, 1.0, 1.5, 2.0])
ax2.grid(axis="x")
ax2.set_xlabel("Contribution to global sea-level rise, mm per year, 1900–2018 (90% confidence interval, Table 1)")
px.mono_ticks(ax2)
hdr = fig.add_axes([px.LEFT, top2 - h2, 0.01, h2])
hdr.axis("off")
px.panel(hdr, 2, "What raised the sea, 1900–2018",
         f"Red: land ice, together {ratio_pub:.1f} times thermal expansion. Water stored on land grew, mostly behind dams.",
         pad=0.55)

px.footer(fig,
          "DATA  Frederikse et al., Nature 584:393 (2020): Table 1 trends and 90% CIs; medians reproduced from the released\n"
          "      ensemble (Zenodo 3862995) to within 0.01 mm a year. Panel 1 from the released annual series. IPCC AR6 SPM.\n"
          "NOTE  From 1971 to 2018 the IPCC puts thermal expansion at 50% of the rise; since 1900 ice loss has done more.",
          NO)
px.save(fig, HERE)
print("saved")

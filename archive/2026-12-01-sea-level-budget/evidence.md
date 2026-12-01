# Evidence

Finding: Global-mean sea-level rise since 1900 is accounted for by the sum of thermal expansion, glacier and ice-sheet mass loss, and changes in land water storage, with land ice contributing about twice as much as thermal expansion.

Type: mechanism.

Source: Frederikse T, Landerer F, Caron L, Adhikari S, Parkes D, Humphrey VW, Dangendorf S, Hogarth P, Zanna L, Cheng L, Wu Y-H. The causes of sea-level rise since 1900. Nature 584(7821), 393–397 (2020). doi:10.1038/s41586-020-2591-3. PubMed 32814886. Released data: https://zenodo.org/records/3862995 (saved in `data/`).

Design: Probabilistic sea-level budget. Observed global-mean sea level reconstructed from tide gauges (with vertical land motion corrections) is compared with independently estimated contributions: thermosteric expansion (ocean temperature profiles), glaciers, Greenland and Antarctic ice sheets, and terrestrial water storage (reservoirs, groundwater, natural variability). 5,000 ensemble members with likelihood weights carry the uncertainties, 1900–2018.

Key numbers:
- Trends 1900–2018 (mm/yr, Table 1, 90% CI): observed 1.56 (1.24–1.89); summed contributions 1.52 (1.20–1.85); glaciers 0.70 (0.52–0.89); thermal expansion (thermosteric) 0.52 (0.34–0.69); Greenland 0.44 (0.35–0.53); Antarctica 0.08 (0.00–0.17); land water −0.21 (−0.34 to −0.08). Transcribed from Table 1 (`data/table1.csv`, excerpt saved). `analysis.py` refits least-squares trends to each of the 5,000 released ensemble members and asserts the likelihood-weighted medians match Table 1 to within 0.01 mm/yr. The ensemble spread alone is narrower than Table 1's intervals (which add trend uncertainty), so the published intervals are used.
- Land ice 1.22 mm/yr = 2.3 times thermal expansion (0.70 + 0.44 + 0.08 over 0.52, from Table 1); the abstract says "twice as much". "Roughly two-thirds as much": thermal 0.52 and Greenland 0.44 against glaciers 0.70.
- About 21 cm since 1900: 209 mm, difference of annual means 1900 to 2018 in the released series; asserted to fall within the IPCC's 0.20 [0.15 to 0.25] m for 1901–2018 (SPM A.1.7).
- Land water: net of reservoir impoundment (lowering sea level), groundwater depletion (raising it, about 12 mm in the released series) and natural variability.
- For comparison (evidence only): over 1971–2018 this dataset gives thermal 42%, glaciers 29%, ice sheets 26%, land water 4%, against the IPCC's 50%, 22%, 20% and 8% (SPM A.4.3); the IPCC combined several datasets.

Corroboration:
- IPCC. Climate Change 2021: The Physical Science Basis, Summary for Policymakers, A.1.7 and A.4.3. doi:10.1017/9781009157896.001. "Heating of the climate system has caused global mean sea level rise through ice loss on land and thermal expansion from ocean warming"; sea level rose 0.20 [0.15 to 0.25] m in 1901–2018. Saved in `data/`.
- WCRP Global Sea Level Budget Group. Global sea-level budget 1993–present. Earth System Science Data 10, 1551–1590 (2018). doi:10.5194/essd-10-1551-2018. International assessment of about 50 teams; the satellite-era budget closes within uncertainties.

Wording check: The physical mechanism (thermal expansion and land-ice melt add water volume or mass to the ocean) is accepted, and the IPCC states the causal link, so "because" and "raised" fit. The shares are measured contributions with stated uncertainty.

Limits: Before the 1950s, ocean temperature and ice data are sparse, so early contributions carry wide uncertainty. Shares depend on the period: since 1971 the IPCC puts thermal expansion at half the rise, while over 1900–2018 ice dominates. Antarctic and land-water terms remain the least certain. Thermal expansion before 1957 comes from a reconstruction based on sea-surface temperatures, and early Greenland and land-water terms from reconstructions and models, so the causes are estimated, not all directly measured. Glaciers exclude Greenland's peripheral glaciers, which are counted with Greenland.

Fact-check: An independent subagent refit the ensemble trends, compared them with the paper's Table 1 (author PDF), confirmed the variable definitions, the IPCC quotes and the WCRP paper, and found no correction or dispute of the budget closure. Verdict: pass with fixes. Changed as a result: the post, chart and notes now use the paper's Table 1 values and 90% intervals (the ensemble-only ranges were too narrow), with the refit kept as a check that the medians match; the ratio is 2.3 from Table 1, without the ensemble-only range; 'measured causes' became 'independently estimated causes'; the land-water sentence now notes groundwater pumping; the ranking of thermal expansion and Greenland is softened; a chart label was moved and dead space trimmed. Table 1 values were checked against the author PDF here.

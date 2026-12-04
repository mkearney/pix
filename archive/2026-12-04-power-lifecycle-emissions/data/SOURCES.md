# Data sources

- `ipcc_ar5_annex3_tableA3-2.txt`: Table A.III.2, "Emissions of selected electricity supply technologies (gCO2eq/kWh)", from IPCC AR5 Working Group III, Annex III: Technology-specific cost and performance parameters (Schlömer S. et al., 2014), p. 1335. PDF: https://www.ipcc.ch/site/assets/uploads/2018/02/ipcc_wg3_ar5_annex-iii.pdf, retrieved 2026-12-04, text extracted with `pdftotext -layout`. `analysis.py` parses this text and checks every value it uses against numbers typed from the table.
- `ipcc_ar6_wg3_ch6_excerpt.txt`: the passage on solar PV life-cycle emissions from IPCC AR6 Working Group III, Chapter 6 (Energy systems), 2022. PDF: https://www.ipcc.ch/report/ar6/wg3/downloads/report/IPCC_AR6_WGIII_Chapter06.pdf, retrieved 2026-12-04; left column of the page only.
- `nrel_harmonization_abstracts.txt`: Crossref metadata and abstracts (retrieved 2026-12-04) for Warner & Heath 2012 (nuclear), Dolan & Heath 2012 (wind) and Whitaker et al. 2012 (coal), Journal of Industrial Ecology 16.
- `owid_unece2021_lifecycle.csv` and `.metadata.json`: Our World in Data grapher "impacts-of-energy-sources" (https://ourworldindata.org/grapher/impacts-of-energy-sources.csv?v=1&csvType=full&useColumnShortNames=true, retrieved 2026-12-04), life-cycle greenhouse gas emissions in kg CO2-eq per MWh (equal to g per kWh), citing UNECE (2021), Carbon Neutrality in the UNECE Region: Integrated Life-cycle Assessment of Electricity Sources. Used as an independent check.

Nothing was read off a figure.

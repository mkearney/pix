# Data sources

- `montenegro_patrinos_2014_excerpt.txt`: abstract, Table 1 text and Tables 3a and 3b of Montenegro C.E., Patrinos H.A., "Comparable estimates of returns to schooling around the world", World Bank Policy Research Working Paper 7020 (2014), doi:10.1596/1813-9450-7020. PDF: https://documents.worldbank.org/curated/en/830831468147839247/pdf/WPS7020.pdf, retrieved 2026-12-05, extracted with `pdftotext -layout`.
- `psacharopoulos_patrinos_2018_excerpt.txt`: abstract and gender section of Psacharopoulos G., Patrinos H.A., "Returns to investment in education: a decennial review of the global literature", World Bank Policy Research Working Paper 8402 (2018), published in Education Economics 26(5):445-458, doi:10.1080/09645292.2018.1484426. PDF: https://documents.worldbank.org/curated/en/442521523465644318/pdf/WPS8402.pdf, retrieved 2026-12-05.
- `openalex_abstracts.txt`: abstracts from OpenAlex (retrieved 2026-12-05) for Dougherty 2005 (Journal of Human Resources, doi:10.3368/jhr.XL.4.969), Schultz 1993 (Journal of Human Resources, doi:10.2307/146291; OpenAlex lists the author as "Tanja Schultz", but the paper is by T. Paul Schultz) and Psacharopoulos & Patrinos 2018.
- `regions.csv`, `levels.csv`: values typed from Tables 3a and 3b of the 2014 paper. `analysis.py` asserts each row against the saved text.

Nothing was read off a figure.

# Data sources

- `cghfbc_2002_excerpt.txt`: passages from the full text of Collaborative Group on Hormonal Factors in Breast Cancer, "Alcohol, tobacco and breast cancer: collaborative reanalysis of individual data from 53 epidemiological studies", Br J Cancer 87:1234-1245 (2002), doi:10.1038/sj.bjc.6600596, PubMed Central PMC2562507 (NCBI E-utilities, efetch db=pmc, retrieved 2026-12-03). Holds the 7.1% trend, the category relative risks, the cumulative incidence by age 80 (8.8 to 13.3 per 100) and the authors' caveats.
- `pubmed_abstracts.txt`: PubMed abstracts (efetch, retrieved 2026-12-03) for PMIDs 12439712 (CGHFBC 2002), 19244173 (Allen et al., JNCI 2009, Million Women Study), 32090238 (Sun et al., Alcohol Alcohol 2020), 41689896 (Arecco et al., Breast 2026) and 25422909 (Bagnardi et al., Br J Cancer 2015).
- `transcribed.csv`: values typed from those texts, with their location. `analysis.py` asserts each one against the saved text.

The paper's Table 2 is published only as an image and was not used. Nothing was read off a figure.

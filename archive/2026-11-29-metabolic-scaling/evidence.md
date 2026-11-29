# Evidence

Finding: Across mammals, basal metabolic rate rises with body mass more slowly than mass itself (exponent about 0.7), so energy use per gram falls with body size.

Type: dose-response.

Source: AnAge Build 15 (2023), Human Ageing Genomic Resources, https://genomics.senescence.info/species/. Cited as AnAge asks: de Magalhães JP, Abidi Z, dos Santos GA, et al. Human Ageing Genomic Resources: updates on key databases in ageing research. Nucleic Acids Res 52(D1), D900–D908 (2024). doi:10.1093/nar/gkad927. (Earlier description: Tacutu et al., NAR 2018, doi:10.1093/nar/gkx1042.) Released data: https://genomics.senescence.info/species/dataset.zip (extract in `data/anage_metabolic.csv`). The law itself: White CR, Seymour RS. Mammalian basal metabolic rate is proportional to body mass^2/3. PNAS 100(7), 4046–4049 (2003). doi:10.1073/pnas.0436428100.

Design: Comparative analysis across species: least-squares regression of log basal metabolic rate (W; AnAge's 'Basal metabolic rate' field) on log body mass at measurement, for the 422 mammal and 171 bird species in AnAge with both values. A long-agreed biological regularity (Kleiber's scaling, 1932, and many later compilations); the claim here is only that the exponent is well below 1.

Key numbers:
- 422 mammals, exponent 0.71 (95% CI 0.69–0.72, treating species as independent), R² 0.95; mass 2.4 g to 3,672 kg (6.2 orders of magnitude). Computed here; asserted to lie within the debated 2/3 to 3/4 range and with the upper CI below 1.
- 171 birds, exponent 0.65 (0.64–0.67). Computed here.
- Etruscan shrew (Suncus etruscus; AnAge 'White-toothed pygmy shrew', 2.4 g) 26.3 W/kg; Asian elephant 0.64 W/kg (shown as 0.6); ratio 41 between these two species. From the AnAge rows; derived here. The fitted line over the same span gives 63 times; both species sit above the line (the elephant by 2.4 times), consistent with the curvature. The elephant value (about 48,000 kcal/day) matches Benedict's classic measurement.
- Human (70 kg, 82.8 W) and deer mouse (20.5 g) labelled on the chart from the AnAge rows.

Corroboration:
- White CR, Seymour RS. PNAS 100, 4046–4049 (2003). doi:10.1073/pnas.0436428100. 619 mammal species from 19 orders; BMR proportional to M^2/3 after accounting for body temperature, digestive state and phylogeny.
- McNab BK. An analysis of the factors that influence the level and scaling of mammalian BMR. Comp Biochem Physiol A 151(1), 5–28 (2008). doi:10.1016/j.cbpa.2008.05.008. 639 species; body mass accounts for 96.8% of variation in BMR.
- Genoud M, Isler K, Martin RD. Comparative analyses of basal rate of metabolism in mammals: data selection does matter. Biol Rev 93, 404–438 (2018). doi:10.1111/brv.12350. The exponent depends on which data are included but stays clearly below 1.
- Kolokotrones T, Savage VM, Deeds EJ, Fontana W. Curvature in metabolic scaling. Nature 464, 753–756 (2010). doi:10.1038/nature08920. The log-log relation is slightly convex, explaining variable exponent estimates; it remains well below proportional.

Wording check: A descriptive scaling relationship across species, not a causal claim; "rose with" and "burns" describe measured rates. The post states that the exact exponent is disputed.

Limits: AnAge compiles measurements from many sources and conditions, and its mammal rates overlap with the compilations cited above, so this is a refit, not independent data. The confidence intervals ignore shared ancestry (phylogenetic methods give somewhat different exponents) and the curvature found by Kolokotrones et al. The single-pair ratio (41 times) depends on which shrew and elephant are compared; the Eurasian pygmy shrew would give 69 times, and the fitted trend 63 times.

Fact-check: An independent subagent recomputed every fit and species value from the CSV (0.709, CI 0.694–0.725; birds 0.655; 26.25 and 0.636 W/kg; ratio 41.25), confirmed the three corroborating papers and found no retraction; disputes concern only the exponent. Verdict: pass with fixes. Changed as a result: 'resting' became 'basal' metabolic rate (AnAge's field); 'pygmy shrew' became 'Etruscan shrew' (Suncus etruscus); the AnAge citation updated to de Magalhães et al. 2024; the 41-times figure is scoped to that pair, with the fitted 63 times and the curvature noted; 'law' became 'relationship'; Genoud et al. 2018 added as recent corroboration; the proportional-line label moved and a curvature note added to panel 2; topic set to Biology.

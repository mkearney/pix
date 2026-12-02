# Evidence

Finding: Mandatory folic acid fortification of grain products reduced the birth prevalence of neural tube defects (spina bifida and anencephaly) by 35% in the United States (in the 8 programmes counting stillbirths and terminations; 28% across all 19), with similar falls elsewhere; randomised trials confirm that folic acid prevents these defects.

Type: effect.

Source: Williams J, Mai CT, Mulinare J, Isenburg J, Flood TJ, Ethen M, Frohnert B, Kirby RS. Updated estimates of neural tube defects prevented by mandatory folic acid fortification, United States, 1995–2011. MMWR Morb Mortal Wkly Rep 64(1), 1–5 (2015). PMID 25590678. Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC4584791/ (no DOI was assigned to this issue). No microdata released; the published table is transcribed.

Design: Before-and-after natural experiment. Data from 19 population-based US birth defects surveillance programmes, 8 of which (Arkansas, Georgia, Iowa, New York, Oklahoma, Puerto Rico, South Carolina, Utah) monitored live births, stillbirths and elective terminations with prenatal ascertainment; the headline figures come from these 8, extrapolated to the national birth total (the paper's stated limitation: they may not represent the whole US); prevalence per 10,000 live births before (1995–1996) and after (1999–2011) the 1998 mandate (140 µg folic acid per 100 g of enriched cereal grain); the optional period 1997–1998 excluded. Estimated annual cases = prevalence × average US annual live births.

Key numbers:
- Anencephaly plus spina bifida, programmes with prenatal ascertainment: 10.7 per 10,000 (1995–1996) to 7.0 (1999–2011); 35% fall (the report's figure); spina bifida 6.5 to 4.0, anencephaly 4.2 to 2.9. Table, transcribed; `analysis.py` asserts the strings and recomputes 35%.
- 4,177 to 2,851 affected pregnancies a year (cases include stillbirths and terminations); 1,326 averted (95% CI 1,122–1,531), given as about 1,300 in the post as in the report's Discussion. Table; the difference is recomputed and asserted.
- Period values 7.3, 7.6, 6.4, 6.9, 7.2, 6.5. Table.
- Canada: 1.58 to 0.86 per 1,000 births, 46% reduction (95% CI 40–51). De Wals 2007 abstract.
- Trials: risk ratio 0.31 (0.17–0.58), five trials, 6,708 births, occurrence and recurrence combined; shown as 69% (42–83%) fewer, 1 − RR. Recurrence alone RR 0.34 (0.18–0.64); occurrence alone one trial, RR 0.07 (0.00–1.32), not significant. Cochrane 2015 abstract.
- Programmes without prenatal ascertainment showed a smaller fall (21% in the report; 6.7 to 5.3), because they miss pregnancies ended after prenatal diagnosis. Noted, not charted.

Corroboration:
- De Wals P, Tairou F, Van Allen MI, et al. Reduction in neural-tube defects after folic acid fortification in Canada. N Engl J Med 357(2), 135–142 (2007). doi:10.1056/NEJMoa067103. 1.9 million births in seven provinces; 46% reduction, larger where baseline rates were higher.
- De-Regil LM, Peña-Rosas JP, Fernández-Gaxiola AC, Rayco-Solon P. Effects and safety of periconceptional oral folate supplementation for preventing birth defects. Cochrane Database Syst Rev 2015(12), CD007950. doi:10.1002/14651858.CD007950.pub3. Randomised trials: folic acid prevents neural tube defects, RR 0.31 (0.17–0.58), high-quality evidence.
- Atta CAM, Fiest KM, Frolkis AD, et al. Global birth prevalence of spina bifida by folic acid fortification status: a systematic review and meta-analysis. Am J Public Health 106(1), e24–e34 (2016). doi:10.2105/AJPH.2015.302902. 123 studies; spina bifida 35.22 vs 52.29 per 100,000 births (live births, stillbirths and terminations) with mandatory vs voluntary fortification.

Wording check: The US and Canadian figures are before-and-after comparisons, but they are replicated across countries, show the expected gradient (larger falls where baseline rates were higher, Canada), red-cell folate rose in parallel, and folic acid's effect is supported by randomised trials, so "cut" fits, as CDC, WHO and USPSTF treat it. The post attributes the trial result to supplements, not to fortification, and scopes the headline to the US.

Limits: Before-and-after comparisons can absorb other changes over time. US rates were already falling before 1998 (after the 1992 supplement advice and voluntary fortification following the 1996 rule), and birth-certificate studies found a smaller fall (Honein et al., JAMA 285:2981, 2001, PMID 11410096: 19%, prevalence ratio 0.81, 0.75 to 0.87, from birth certificates, which miss many cases). The 35% / 28% / 21% spread depends on case ascertainment; rising terminations do not explain the fall in the 8 programmes, which count terminations. The trial figure is for supplements taken around conception, a larger dose than fortification gives most women.

Fact-check: An independent subagent confirmed every number against the PMC full text and the abstracts, and found no retraction or correction. Verdict: pass with fixes. Changed as a result: figures scoped to the 8 programmes with prenatal ascertainment (with 28% across all 19 added); the numerator described as including stillbirths and terminations; 1,326 given as about 1,300 affected pregnancies, with the CI in the Evidence line; the trial result described as occurrence and recurrence combined, many in repeat pregnancies, and 'show the cause' removed; the headline scoped to the US; panel 2 retitled to avoid implying equal effects; the earlier US decline added to Limits; topic set to Food & farming; Atta 2016 described as consistent, not a replication.

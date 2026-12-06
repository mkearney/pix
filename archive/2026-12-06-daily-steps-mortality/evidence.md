# Evidence

Finding: Among adults, more daily steps go with a lower death rate, steeply at first and then levelling off: 40% lower at a median 5,801 steps than at 3,553, and 53% lower at 10,901.

Type: dose-response.

Source: Paluch A.E., Bajpai S., Bassett D.R., et al. (Steps for Health Collaborative). Daily steps and all-cause mortality: a meta-analysis of 15 international cohorts. Lancet Public Health 7(3), e219–e228 (2022). doi:10.1016/S2468-2667(21)00302-9. PMID 35247352. Full text (CC BY): https://pmc.ncbi.nlm.nih.gov/articles/PMC9289978/. No pooled data released; values transcribed from the text.

Design: Meta-analysis of 15 prospective cohorts (7 published, 8 unpublished at the time) from the USA, Europe, Japan, Australia and one 40-country trial cohort, with steps counted by accelerometer or pedometer; 47,471 adults (mean age 65, 68% women, over 70% White), 3,013 deaths, median follow-up 7.1 years. Each cohort's participants were split into quartiles of steps per day; adjusted hazard ratios were pooled with random effects, and restricted cubic splines tested the shape (non-linear, p<0.0001) and age interaction (p=0.012).

Key numbers: all from the Summary and Results, asserted in analysis.py.
- Quartile medians 3,553, 5,801, 7,842 and 10,901 steps a day.
- Hazard ratios against quartile 1: 0.60 (0.51–0.71), 0.55 (0.49–0.62), 0.47 (0.39–0.57). "40%, 45%, 53% lower" are 1 − HR, computed here.
- Plateau at about 6,000–8,000 steps a day in adults aged 60 and over, and 8,000–10,000 under 60 (Results, spline model).
- Top vs bottom quartile by follow-up: 0.32 (0.25–0.41) in 6 studies under 6 years; 0.57 (0.49–0.66) in 9 studies of 6 years or more (Results).
- Ding 2025: 7,000 vs 2,000 steps HR 0.53 (0.46–0.60), 14 studies (abstract).
- Banach 2023: HR 0.85 (0.81–0.91) per 1,000 more steps, 17 cohorts, 226,889 people (abstract).

Corroboration:
- Ding D., Nguyen B., Nau T., et al. Daily steps and health outcomes in adults: a systematic review and dose-response meta-analysis. Lancet Public Health 10(8), e668–e681 (2025). doi:10.1016/S2468-2667(25)00164-1. 57 studies from 35 cohorts; all-cause mortality falls non-linearly with inflection at around 5,000–7,000 steps; 7,000 vs 2,000 steps HR 0.53.
- Banach M., Lewek J., Surma S., et al. The association between daily step count and all-cause and cardiovascular mortality: a meta-analysis. European Journal of Preventive Cardiology 30(18), 1975–1985 (2023). doi:10.1093/eurjpc/zwad229. 17 cohorts, 226,889 participants; 15% lower all-cause mortality per 1,000 steps. A corrigendum exists (doi:10.1093/eurjpc/zwad263); its content could not be read here, so this source is cited in text only, not charted.
- Ding et al. also published an erratum (Lancet Public Health 10(9):e731, doi:10.1016/S2468-2667(25)00199-9); its content could not be read here, and the abstract saved on 2026-12-06 is the current PubMed version.
- These meta-analyses overlap with Paluch in some cohorts, so they are not fully independent; Ding and Banach include several cohorts that Paluch did not.

Wording check: All studies are observational, so the post uses "goes with", "had a lower death rate" and "the link", never "walking cuts" or "prevents". The chart footer says it is not proof of cause.

Limits: Reverse causation is the main worry: people who are already ill take fewer steps. The association was much stronger in studies with under 6 years of follow-up (HR 0.32) than in longer ones (0.57); the paper reads this as recent activity mattering more and lists reverse causation as a possible limitation, and excluding deaths in the first 2 years weakened but did not remove the association. The quartile 2 result partly rests on published studies: HR 0.54 in published versus 0.73 in unpublished cohorts (appendix p31). Overall death rate 10.1 per 1,000 participant-years. Steps were measured once, over about a week, and devices differ. Participants were mostly older and mostly White; the hazard ratios are relative to the least active quarter, not to zero steps.

Fact-check: Independent check passed with fixes. All numbers and design details were confirmed against a fresh copy of the full text and the abstracts; no retractions or expressions of concern. Changes made: the headline now describes the shape ("Death rates fall steeply up to about 6,000 daily steps") instead of an unanchored "40% lower"; the reverse-causation reading of the follow-up split is hedged in the post and chart, with the paper's own interpretation in Limits; "over 60" corrected to "aged 60 and over"; panel 1's subtitle now says the flattening comes from the paper's spline model; added the overall death rate, the published versus unpublished difference and the Ding erratum.

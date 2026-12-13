# Module 03b: Mean vectors and MANOVA

| | |
|---|---|
| Suggested owner | Petr (can be swapped) |
| Suggested dates | Dec 15-17 |
| Notebook | `notebooks/module_03b_mean_vectors_manova.ipynb` |
| Conclusion file | `docs/conclusions/module_03b_conclusion.md` |

## Question
Do the cultivars differ in their mean vector of size and colour, and by how much?

## Input
`clean_z.csv` for the tests, `clean_raw.csv` for intervals in original units; Box's M result from 03a.

## Variables
Mean-vector intervals: DOKOL, MINOR_AXIS, MeanRR, MeanRG. Two-sample and MANOVA: all P13; groups `Class`.

## Suggested steps
1. Mean-vector inference for one cultivar (DOKOL): simultaneous $T^2$ and Bonferroni confidence intervals, confirmed by bootstrap. Do **not** test one random half against the other half's mean: it treats an estimate as known and rejects 27% of the time instead of 5%.
2. Say in words what the intervals mean, in pixels and colour units.
3. Two cultivars, DOKOL vs SAFAVI: separate-covariance $T^2$ with a null-centred bootstrap p-value (pooled $T^2$ shown as the classical method).
4. One-way MANOVA across the 7 cultivars (four statistics), then a separate-covariance Wald statistic with a null-centred bootstrap (shift every group to a common mean, resample within groups).
5. Welch ANOVA per variable with Holm correction and eta2; name the variables that differ most and least. Claim that particular pairs differ only after adjusted pairwise tests.

## Output
tables in the notebook, a CI table, conclusion file.

## Compare
DOKOL intervals; DOKOL vs SAFAVI; 7 cultivars at once.

## Reference values (pilot run, Claude 2026-12-06)
DOKOL means (95% bootstrap): MINOR_AXIS 342.95 (337.7 to 348.5), MeanRR 123.63 (120.3 to 126.6), MeanRG 120.52 (116.8 to 123.9); DOKOL vs SAFAVI pooled $T^2$ 7,755.5, separate-covariance 7,792.7; Wilks 0.001632, Pillai 2.9588, HL 21.9728, Roy 10.5903; Wald (7 groups, transformed) 31,095.7 against a bootstrap 95% cutoff of about 124; all 21 pairs differ after Holm; eta2 MINOR_AXIS 0.888, MeanRR 0.772, KurtosisRG 0.757, StdDevRG 0.406.

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_03b.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without the fruit flagged as outliers, and with the abnormal fruit kept where it matters (protocol section 4), and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

## Summary at the end of the module
When the module is done, fill `docs/conclusions/module_03b_conclusion.md`. It already has the definitions, one result block per planned figure or table, the likely limitations and the references. Your part is to write Observation, Statistical evidence and Conclusion for each block, and the **Module conclusion**: three to five sentences that summarise the module, with every number taken from your results. This summary also feeds the slide card.

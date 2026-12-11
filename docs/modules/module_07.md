# Module 07: Canonical correlation (bonus)

| | |
|---|---|
| Suggested owner | unassigned (whoever finishes early) (can be swapped) |
| Suggested dates | by Dec 20 |
| Notebook | `notebooks/module_07_cca.ipynb` |
| Conclusion file | `docs/conclusions/module_07_conclusion.md` |

## Question
How are the mean and spread of the colour channels related to their skewness and kurtosis?

## Input
`clean_z.csv`.

## Variables
Set A: MeanRR, MeanRG, MeanRB, StdDevRR, StdDevRG, StdDevRB. Set B: SkewRR, SkewRG, SkewRB, KurtosisRR, KurtosisRG, KurtosisRB.

## Suggested steps
1. CCA by SVD; sequential Wilks tests labelled approximate (they assume normality); permutation test for the first correlation and bootstrap intervals. A held-out check shows generalization, not significance.
2. Canonical loadings; note that both sets come from the same pixels, so a high first correlation is expected.

## Output
table, conclusion file.

## Compare
set A vs set B.

## Reference values (pilot run, Claude 2026-12-06)
canonical correlations 0.955, 0.822, 0.640, 0.414, 0.318, 0.032; roots 1 to 5 significant (p <= 8.1e-20), root 6 not (p 0.343); held-out first correlation 0.954.

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_07.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without the fruit flagged as outliers, and with the abnormal fruit kept where it matters (protocol section 4), and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

## Summary at the end of the module
When the module is done, fill `docs/conclusions/module_07_conclusion.md`. It already has the definitions, one result block per planned figure or table, the likely limitations and the references. Your part is to write Observation, Statistical evidence and Conclusion for each block, and the **Module conclusion**: three to five sentences that summarise the module, with every number taken from your results. This summary also feeds the slide card.

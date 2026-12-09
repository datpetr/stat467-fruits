# Module 07: Canonical correlation (bonus)

| | |
|---|---|
| Suggested owner | unassigned (whoever finishes early) (can be swapped) |
| Suggested dates | by Dec 17 |
| Notebook | `notebooks/module_07_cca.ipynb` |
| Conclusion file | `docs/conclusions/module_07_conclusion.md` |

## Question
How are the mean and spread of the colour channels related to their skewness and kurtosis?

## Input
`clean_z.csv`.

## Variables
Set A: MeanRR, MeanRG, MeanRB, StdDevRR, StdDevRG, StdDevRB. Set B: SkewRR, SkewRG, SkewRB, KurtosisRR, KurtosisRG, KurtosisRB.

## Suggested steps
1. CCA by SVD; sequential Wilks tests; confirm with a held-out or permutation check.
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

## Questions the examiner may ask
- Why is a high correlation not independent evidence here?
- How many canonical pairs can there be?

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without outliers (and without the zero-free check: see protocol section 4) and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

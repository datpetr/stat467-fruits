# Module 04a: PCA and principal components regression

| | |
|---|---|
| Suggested owner | Liza (can be swapped) |
| Suggested dates | Dec 13-14 |
| Notebook | `notebooks/module_04a_pca_pcr.ipynb` |
| Conclusion file | `docs/conclusions/module_04a_conclusion.md` |

## Question
How many dimensions describe the 13 variables, and can they predict MAJOR_AXIS?

## Input
`clean_z.csv` (PCA); `clean_raw.csv` (PCR with transform inside each fold).

## Variables
PCA on P13. PCR: predictors P13, target `MAJOR_AXIS` (px).

## Suggested steps
1. Eigenvalues of the correlation matrix, scree plot, Kaiser rule, parallel analysis, cumulative variance.
2. Loadings of the first three components; name them.
3. VIF table.
4. PCR with 5-fold CV stratified by cultivar, k = 1 to 13, transform and PCA refitted inside each training fold. Compare with OLS **on the same transformed predictors** (identical to PCR with all 13), OLS on raw predictors, and MINOR_AXIS alone. Choose k inside the training folds (nested CV). If k = 13, say there is no dimension reduction.

## Output
- [PCA and PCR curves](../../figures/pca_and_pcr.png) and [executed notebook](../../notebooks/module_04a_pca_pcr.ipynb)
- [Variance](../../figures/module_04a_variance.csv), [correlation loadings](../../figures/module_04a_loadings.csv) and [PCR results](../../figures/module_04a_pcr.csv)
- [Conclusion and limitations](../conclusions/module_04a_conclusion.md) and [slide card for slides 8 and 9](../../presentation/slide_cards/module_04a.md)
- [Slide 8 chart](../../figures/module_04a_cumulative.png) and [slide 9 chart](../../figures/module_04a_pcr_comparison.png)

## Compare
k components vs all 13; PCR vs OLS vs MINOR_AXIS alone vs mean baseline.

## Reference values (pilot run, Claude 2026-12-06)
eigenvalues 8.474, 1.717, 1.087 (65.2 / 78.4 / 86.8 percent); Kaiser keeps 3, parallel analysis keeps 2; CV RMSE: PCR k = 3 95.0 px, PCR k = 13 = OLS on transformed 64.6, OLS on raw 67.3, MINOR_AXIS alone 95.0. The gain over raw OLS comes from the transform, not from PCA.

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_04a.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Suggested definition of done
- [x] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [x] Each figure and table has Observation, Statistical evidence, Conclusion.
- [x] Conclusion file filled in; slide card written; glossary terms added.
- [x] Key result rerun without the fruit flagged as outliers, and with the abnormal fruit kept where it matters (protocol section 4), and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

## Summary at the end of the module
When the module is done, fill `docs/conclusions/module_04a_conclusion.md`. It already has the definitions, one result block per planned figure or table, the likely limitations and the references. Your part is to write Observation, Statistical evidence and Conclusion for each block, and the **Module conclusion**: three to five sentences that summarise the module, with every number taken from your results. This summary also feeds the slide card.

# Module 05b: Quadratic discriminant analysis

| | |
|---|---|
| Suggested owner | Sam (can be swapped) |
| Suggested dates | Dec 15-19 |
| Notebook | `notebooks/module_05b_qda.ipynb` |
| Conclusion file | `docs/conclusions/module_05b_conclusion.md` |

## Question
Does allowing different covariance matrices improve the classification?

## Input
`clean_raw.csv` with the transform inside each fold; `cv_classifier` from 05a (same folds).

## Variables
Predictors P13; target `Class`.

## Suggested steps
1. Call `cv_classifier(model='qda')`; also a regularized version.
2. One table LDA vs QDA: CV accuracy, APER, AER.
3. Conclusion: Box's M says covariances differ; does CV agree?

## Output
comparison table, conclusion file.

## Compare
LDA vs QDA.

## Reference values (pilot run, Claude 2026-12-06)
QDA and LDA CV accuracy both about 0.92; their difference (0.2 points, 95% CI about -1.8 to 1.4) is not significant, so do not call either better. Any tuning of the regularization belongs inside the training folds.

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_05b.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without the fruit flagged as outliers, and with the abnormal fruit kept where it matters (protocol section 4), and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

## Summary at the end of the module
When the module is done, fill `docs/conclusions/module_05b_conclusion.md`. It already has the definitions, one result block per planned figure or table, the likely limitations and the references. Your part is to write Observation, Statistical evidence and Conclusion for each block, and the **Module conclusion**: three to five sentences that summarise the module, with every number taken from your results. This summary also feeds the slide card.

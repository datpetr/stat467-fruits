# Module 05a: Linear discriminant analysis

| | |
|---|---|
| Suggested owner | Liza (can be swapped) |
| Suggested dates | Dec 13-17 |
| Notebook | `notebooks/module_05a_lda.ipynb` |
| Conclusion file | `docs/conclusions/module_05a_conclusion.md` |

## Question
How accurately can the cultivar be classified from size and colour?

## Input
`clean_raw.csv`. The transform is fitted inside each training fold: `make_pipeline(PowerTransformer(), LinearDiscriminantAnalysis())`. Not `clean_z.csv`, which was transformed using all rows.

## Variables
Predictors P13; target `Class` (7).

## Suggested steps
1. Write `cv_classifier` first and push it (module 05b calls it).
2. Repeated 5-fold stratified CV; majority-class baseline; confusion matrix; per-class sensitivity and specificity.
3. 70/30 stratified hold-out: APER and AER.

## Output
`figures/confusion_matrices.png`, tables, conclusion file.

## Compare
LDA vs majority-class baseline; training vs test error.

## Reference values (pilot run, Claude 2026-12-06)
baseline 0.227; LDA CV accuracy about 0.92 with the transform inside each fold; most errors DEGLET with DOKOL and SOGAY, SOGAY with DEGLET.

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_05a.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without the fruit flagged as outliers, and with the abnormal fruit kept where it matters (protocol section 4), and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

## Summary at the end of the module
When the module is done, fill `docs/conclusions/module_05a_conclusion.md`. It already has the definitions, one result block per planned figure or table, the likely limitations and the references. Your part is to write Observation, Statistical evidence and Conclusion for each block, and the **Module conclusion**: three to five sentences that summarise the module, with every number taken from your results. This summary also feeds the slide card.

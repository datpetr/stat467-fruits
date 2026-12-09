# Module 05a: Linear discriminant analysis

| | |
|---|---|
| Suggested owner | Liza (can be swapped) |
| Suggested dates | Dec 12-16 |
| Notebook | `notebooks/module_05a_lda.ipynb` |
| Conclusion file | `docs/conclusions/module_05a_conclusion.md` |

## Question
How accurately can the cultivar be classified from size and colour?

## Input
`clean_z.csv`.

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
baseline 0.227; LDA CV accuracy 0.925 (SD 0.016); APER 0.059, AER 0.089; most errors DEGLET with DOKOL (15) and SOGAY (16), SOGAY with DEGLET (11).

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_05a.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Questions the examiner may ask
- Why is accuracy compared with the baseline?
- Why do DEGLET and SOGAY get confused?
- What is APER and why is it optimistic?

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without outliers (and without the zero-free check: see protocol section 4) and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

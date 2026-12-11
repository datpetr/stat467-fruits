# Module 04b: Factor analysis and rotation

| | |
|---|---|
| Suggested owner | Sam (can be swapped) |
| Suggested dates | Dec 14-18 |
| Notebook | `notebooks/module_04b_factor_analysis.ipynb` |
| Conclusion file | `docs/conclusions/module_04b_conclusion.md` |

## Question
Do the colour moments reduce to a few interpretable latent factors?

## Input
`clean_z.csv`.

## Variables
P13.

## Suggested steps
1. Bartlett test and KMO with MSA per variable; drop variables with MSA < 0.5 if any.
2. Number of factors: decide independently of the PCA count, using residual correlations (RMSR) and interpretability; show parallel analysis too (for PCA it says 2, the factor version says 7 or more, so it does not settle it).
3. Maximum likelihood with varimax and promax, compared with minres or principal-axis factoring; communalities; factor correlations. Do not lean on the ML fit test (it assumes normality).
4. Name the factors; list weak variables.

## Output
loading tables, `figures/factor_loadings.png`, conclusion file.

## Compare
varimax vs promax; 2 vs 3 vs 4 factors.

## Reference values (pilot run, Claude 2026-12-06)
KMO 0.855 (MINOR_AXIS lowest 0.60); Bartlett chi2 18,610, df 78; RMSR for 3 factors 0.037 (ML), 0.030 (minres); 3 factors cumulative 0.804; promax F1 colour level, F2 colour spread, F3 mixed; factor correlations 0.58 / -0.66 / -0.49; MINOR_AXIS communality 0.26.

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_04b.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without the fruit flagged as outliers, and with the abnormal fruit kept where it matters (protocol section 4), and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

## Summary at the end of the module
When the module is done, fill `docs/conclusions/module_04b_conclusion.md`. It already has the definitions, one result block per planned figure or table, the likely limitations and the references. Your part is to write Observation, Statistical evidence and Conclusion for each block, and the **Module conclusion**: three to five sentences that summarise the module, with every number taken from your results. This summary also feeds the slide card.

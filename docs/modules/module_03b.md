# Module 03b: Mean vectors and MANOVA

| | |
|---|---|
| Suggested owner | Petr (can be swapped) |
| Suggested dates | Dec 12-15 |
| Notebook | `notebooks/module_03b_mean_vectors_manova.ipynb` |
| Conclusion file | `docs/conclusions/module_03b_conclusion.md` |

## Question
Do the cultivars differ in their mean vector of size and colour, and by how much?

## Input
`clean_z.csv`; Box's M result from 03a.

## Variables
One-sample T2: MINOR_AXIS, MeanRR, MeanRG. Two-sample T2 and MANOVA: all P13; groups `Class`.

## Suggested steps
1. One-sample T2 as a negative control (random half vs other half; should not reject) and a shifted-mean check.
2. Simultaneous and Bonferroni CIs for MINOR_AXIS, MeanRR, MeanRG.
3. Two-sample T2: DOKOL vs SAFAVI with a permutation p-value.
4. One-way MANOVA across the 7 cultivars (four statistics) and a permutation test of Pillai's trace.
5. Univariate ANOVAs with Bonferroni and eta2; name the variables that differ most and least.

## Output
tables in the notebook, a CI table, conclusion file.

## Compare
random half vs half (no effect expected); DOKOL vs SAFAVI; 7 cultivars at once.

## Reference values (pilot run, Claude 2026-12-06)
random half: T2 2.23, p 0.529 (n = 449); shifted 0.25 SD: T2 144.18; DOKOL vs SAFAVI T2 7,755.5, F 578.7, permutation p 0.0005; Wilks 0.001632, Pillai 2.9588, HL 21.9728, Roy 10.5903; eta2 MINOR_AXIS 0.888, MeanRR 0.772, KurtosisRG 0.757, StdDevRG 0.406.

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

# Module 02: Exploratory data analysis

| | |
|---|---|
| Suggested owner | Sam (can be swapped) |
| Suggested dates | Dec 12-13 |
| Notebook | `notebooks/module_02_eda.ipynb` |
| Conclusion file | `docs/conclusions/module_02_conclusion.md` |

## Question
How much can width and colour tell us about fruit length, and how do the relationships vary by cultivar?

## Input
`clean_raw.csv`, `clean_z.csv`.

## Variables
P13, `MAJOR_AXIS`, `AREA`, `Class`.

## Suggested steps
1. Define the length target, predictors and cultivar labels. Summarize variable types, ranges, means, SDs, skew and cultivar counts.
2. Plot length, width and mean RR by cultivar, plus the distribution of pixel area.
3. Use shared-axis width–length scatterplots and residuals from a pooled width-only line to compare cultivars.
4. Compare raw length correlations and width-adjusted colour correlations, pooled and within cultivars.
5. Compare leading predictor pairs and VIFs before and after transformation. Include full pairwise matrices in the appendix.
6. Check sensitivity to unusual fruit and close with the research questions and held-out regression comparison.

## Output
`figures/corr_heatmap.png`, `figures/cultivar_distributions.png`, `figures/length_by_width.png`, variable summary, residual table, width-adjusted comparison and research questions.

## Compare
Fruit length vs each predictor, pooled and within cultivars. Compare predictor overlap and cultivar distributions.

## Reference values (pilot run, Claude 2026-12-06)
max |r| 0.977; 15 variable pairs above 0.8; MAJOR_AXIS mean 750.3 px, SD 143.3 px.

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_02.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without the fruit flagged as outliers, and with the abnormal fruit kept where it matters (protocol section 4), and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

## Summary at the end of the module
When the module is done, fill `docs/conclusions/module_02_conclusion.md`. It already has the definitions, one result block per planned figure or table, the likely limitations and the references. Your part is to write Observation, Statistical evidence and Conclusion for each block, and the **Module conclusion**: three to five sentences that summarise the module, with every number taken from your results. This summary also feeds the slide card.

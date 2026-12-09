# Module 01: Data cleaning

| | |
|---|---|
| Suggested owner | Petr (can be swapped) |
| Suggested dates | Dec 9-10 |
| Notebook | `notebooks/module_01_data_cleaning.ipynb` |
| Conclusion file | `docs/conclusions/module_01_conclusion.md` |

## Question
Is the data clean and one trusted file ready for every other module?

## Input
`data/raw/dates.csv`.

## Variables
All 35 columns are inspected; the file written for analysis keeps the 13 predictors (P13), `MAJOR_AXIS`, `AREA`, `Class`.

## Suggested steps
1. Read the file; check shape (898 x 35), missing values, duplicate rows, class counts.
2. Find the fruit with MINOR_AXIS = 2.28 px (all others 228 to 766); suggested: remove it and log the reason (897 rows remain).
3. Check the 19 variables kept out of the predictors (`config.DROPPED`): duplicate pairs by correlation, variance inflation, correlation with MAJOR_AXIS. Revisit each reason; write any change in `docs/decisions.md`.
4. Yeo-Johnson then z-score the 13 predictors (`config.PREDICTORS`); compare skew before and after.
5. Write `clean_raw.csv`, `clean_z.csv`, `cleaning_log.csv`.

## Output
`data/processed/clean_raw.csv` (897 rows, original units), `clean_z.csv`, `cleaning_log.csv`, a before/after table.

## Compare
before vs after transform (skew, kurtosis); the abnormal fruit vs the range of the others.

## Reference values (pilot run, Claude 2026-12-06)
897 rows; 0 missing; 0 duplicate rows; ALLdaub4 correlation 1.0 with MeanR*; Entropy VIF 259.6 / 316.9 / 90.8 in the 19-variable set.

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_01.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without the fruit flagged as outliers, and with the abnormal fruit kept where it matters (protocol section 4), and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

## Summary at the end of the module
When the module is done, fill `docs/conclusions/module_01_conclusion.md`. It already has the definitions, one result block per planned figure or table, the likely limitations and the references. Your part is to write Observation, Statistical evidence and Conclusion for each block, and the **Module conclusion**: three to five sentences that summarise the module, with every number taken from your results. This summary also feeds the slide card.

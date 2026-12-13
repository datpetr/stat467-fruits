# Module 03a: Distributional assumptions

| | |
|---|---|
| Suggested owner | Sam (can be swapped) |
| Suggested dates | Dec 13-14 |
| Notebook | `notebooks/module_03a_assumptions.ipynb` |
| Conclusion file | `docs/conclusions/module_03a_conclusion.md` |

## Question
Do the data meet the assumptions behind $T^2$ and MANOVA, and which statistic should we trust?

## Input
`clean_raw.csv`, `clean_z.csv`.

## Variables
P13 as one vector; `Class` for covariance checks.

## Suggested steps
1. Shapiro-Wilk per variable and Q-Q plots **within each cultivar**, raw vs transformed. Report max abs skew and excess kurtosis per cultivar; pooled values hide problems (SAFAVI).
2. Mardia skewness and kurtosis, Henze-Zirkler, squared Mahalanobis distance vs chi-square(13) Q-Q, **per cultivar**; check each covariance matrix's condition number.
3. Box's M across 7 cultivars, plus Levene (median) per variable.
4. Write one paragraph: what fails, and the fix (CLT with bootstrap confirmation, separate covariances) from `docs/analysis_protocol.md` sections 3 and 3b.

## Output
tables in the notebook; `figures/mvn_qq.png`; conclusion file.

## Compare
raw vs transformed; cultivar vs cultivar (covariances).

## Reference values (pilot run, Claude 2026-12-06)
Pooled (pilot): Shapiro rejects 13/13 raw, 11/13 transformed; Mardia kurtosis z 136.2 to 16.1; Box's M 7,065.6 to 4,739.0 (df 546); Levene rejects 13/13 raw, 12/13 transformed (the pilot's 11 was wrong). Per cultivar, transformed: SAFAVI max abs skew 1.73, max excess kurtosis 7.12; BERHI skew 1.06; IRAQI skew 1.25.

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_03a.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without the fruit flagged as outliers, and with the abnormal fruit kept where it matters (protocol section 4), and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

## Summary at the end of the module
When the module is done, fill `docs/conclusions/module_03a_conclusion.md`. It already has the definitions, one result block per planned figure or table, the likely limitations and the references. Your part is to write Observation, Statistical evidence and Conclusion for each block, and the **Module conclusion**: three to five sentences that summarise the module, with every number taken from your results. This summary also feeds the slide card.

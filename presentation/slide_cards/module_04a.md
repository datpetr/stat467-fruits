# Module 04a · Liza · Slides 8 and 9

[Notebook](../../notebooks/module_04a_pca_pcr.ipynb) · [Detailed findings](../../docs/conclusions/module_04a_conclusion.md) · [Number trace](../number_trace.csv)

## Slide 8 · The first four components capture 90.8% of the variation

**Presenter** · Liza · 90 seconds\
**Question** · Can we summarize the fruit in fewer measurements while preserving width?\
**Figure** · [Cumulative variance](../../figures/module_04a_cumulative.png)\
**Terms** · A principal component combines measurements into a new variable. The score is one fruit’s value on that component. Cumulative explained variance is the share of total variation retained so far.

| Key number | Meaning | Notebook cell |
|---|---|---|
| 13 | Original predictors, width and twelve colour summaries | `3f114de1` |
| 86.8% | Variation retained by three PCs | `variance-table` |
| 90.8% | Variation retained by four PCs | `variance-table` |

**Conclusion** · Four scores reach our descriptive target and preserve width more closely than three.

### Suggested explanation

Sam showed that several colour measurements move together. We wanted to know how much detail we could keep if we replaced our original measurements with a shorter description of each fruit.

We reduced skew and gave each measurement the same starting variance. PCA combines those measurements into uncorrelated scores. Across all fruit, the first mainly reflects colour level, the second variation in colour across a fruit, and the third width with some colour mixed in.

Follow the curve from three to four. That step takes us past our 90% target. We also checked what it buys us in pixels. Reconstructing width from three scores missed by about 34 pixels on average. With four, that fell to about 19. Width was already an input. Could the same number of scores predict a different measurement, the fruit’s length?

## Slide 9 · Full PCR matches regression on transformed inputs

**Presenter** · Liza · 90 seconds\
**Question** · How many components predict length best on held-out fruit?\
**Figure** · [Held-out length error](../../figures/module_04a_pcr_comparison.png)\
**Terms** · PCR fits a regression on component scores. Ordinary least squares (OLS) minimizes squared training errors. RMSE measures prediction error in pixels and gives larger misses more weight.

| Key number | Meaning | Notebook cell |
|---|---|---|
| 95.1 px | Width alone | `pcr-results` |
| 86.5 px | PCR with four components | `pcr-results` |
| 64.7 px | Selected PCR with all 13 components and OLS on transformed inputs | `pcr-results` |
| 62.8 px | Cultivar name alone (baseline) | `baseline-table` |
| 55.3 px | Cultivar, width and colour; 56.2 px without colour | `baseline-table` |

**Conclusion** · The full model improved on width alone overall, and keeping all components gave no reduction in dimension.

### Suggested explanation

We predicted length on fruit held out of training. Shorter bars mean smaller prediction errors. Every method faced the same fruit. We picked the number of scores inside the training data, repeating the transformation and PCA each time.

The four scores from our descriptive choice beat width alone. But all five training sets selected all 13 components. A measurement can vary very little across the sample and still help predict length.

Look at the last two bars. When we keep every component, PCA rotates the coordinates and preserves all the information available to a linear regression. That explains the tie. The small improvement over raw regression came from transforming the inputs.

One caution about colour. Knowing only the cultivar already gives an error of about 63 pixels, and once we know the cultivar and width, colour adds about one pixel. Colour helps when the cultivar is unknown, mostly because it tells us about the cultivar.

The overall result also hides differences. PCR substantially improved predictions for Safavi, while width alone worked better for three cultivars. We also saw systematic errors at different fruit sizes.

## If asked

- **Would PC3 still mean width within a cultivar?** We describe all fruit together, so differences between cultivars are part of the variation. When we subtract each cultivar’s averages and standardize again, width tracks PC4 most closely. Four scores then capture 81.5% of the variation, compared with 90.8% overall.
- **Does PCA require normal data?** No. We transformed to reduce skew and standardized so the units would not decide which measurement dominates. Skipping the transformation changes PC2–PC4 more than PC1.
- **What can PCA miss?** The relationship between RR skewness and kurtosis bends. A line explains 24% of the variation in RR kurtosis, while a quadratic curve explains 66%.
- **What happened when you used ranks?** We still needed four PCs to reach 90% when we ranked each measurement. The four captured 90.8% with Pearson and 90.9% with Spearman. Width stayed strongest on PC3. Both methods can miss a U-shape.
- **Why four when Kaiser gives three and parallel analysis two?** Both parallel analyses support two. We chose a compact description reaching 90% and checked the width gain. These criteria ask different questions. PC4 adds the most detail for RR kurtosis and width.
- **How did you avoid leakage?** The descriptive scores stay in PCA. We re-estimated all transformations and axes inside each training split. The inner folds chose the count. The outer folds measured error.
- **How stable was the result?** The first four directions stayed similar in 2,000 resamples and after we removed the 11 flagged fruit. Restoring the measurement with width 2.28 pixels reversed the PCR comparison with raw OLS. The cleaning decision preceded regression.
- **Why not just use the cultivar?** Colour improves length prediction when the cultivar is unknown, mostly because it carries information about the cultivar. Our question assumes we only have measurements from the photograph. With the cultivar known, the error is 56.2 px using width and 55.3 px adding colour.
- **Which colour information helps most?** Skewness. Width with the three skewness measurements gives 70.0 px against 95.1 px for width alone (`figures/module_04a_colour_groups.png`). With the cultivar known, no group adds more than about 1 px.
- **What can we generalize?** Errors varied by cultivar and size. We have no batch identifiers with which to test performance on a new imaging batch.

> 2026-12-30 (D38): in the 13-slide deck this module is on slides 9 to 11 (Liza) and 12 (Petr); speakers and times are in `presentation/outline.md`.

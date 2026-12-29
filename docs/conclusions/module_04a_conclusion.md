# Module 04a · Principal components and regression

Owner · Liza\
Status · Done. Reviewed by Petr on 2026-12-22; awaiting the group explain-back.

[Executed notebook](../../notebooks/module_04a_pca_pcr.ipynb) · [Slides 8 and 9](../../presentation/slide_cards/module_04a.md) · [Number trace](../../presentation/number_trace.csv)

## Question and data

How compactly can we describe a date? How many components help us predict its length?

The 897 cleaned fruit each have 13 measurements in P13. One is width. The other twelve summarize pixel intensities within each fruit in channels RR, RG and RB. Each channel supplies a mean, a standard deviation, skewness (asymmetry) and kurtosis (sensitivity to extreme intensities relative to the spread). The source leaves the exact channel definitions unclear.

For description we used the correlation matrix of the Yeo–Johnson transformed and standardized measurements in `clean_z.csv`. A principal component (PC) is a weighted sum of these measurements. Successive components capture as much remaining variation as possible while staying uncorrelated with earlier components. A fruit’s value on an axis is its score. We used `raw_row` to match files. The main PCA uses only the 13 measurements. Cultivar labels help us check how much the pooled results depend on differences between cultivars. All random steps use `config.SEED` (467).

## PCA · How much information repeats?

### PCA assumptions and checks · notebook section 0

Our question concerns variation across all fruit. Descriptive PCA finds linear combinations and does not require normally distributed measurements. Yeo–Johnson reduces skew and the influence of extreme values. Standardization gives a measurement in pixels the same initial variance as each colour measurement.

**Observation** · We checked the predictors without row identifiers and repeated the transformation on the matched fruit.\
**Statistical evidence** · Both files have 13 numeric inputs, zero missing entries and zero duplicate predictor rows. All transformed variances equal one using divisor *n*. Repeating the transformation reproduces the saved values within one millionth. Maximum absolute skew falls from 4.46 to 0.30.\
**Conclusion** · The saved inputs match the intended preparation. We check the effect of the transformation separately in section 4.

### Predictor correlations · notebook section 1

The Kaiser–Meyer–Olkin (KMO) index compares ordinary correlations with those left after accounting for the other variables. Values closer to one indicate more shared variation.

**Observation** · The three channel means tend to move together.\
**Statistical evidence** · KMO is 0.855. Of the 78 pairs, 15 have an absolute correlation above 0.8. Mean RR and mean RG have the strongest correlation, 0.982.\
**Conclusion** · Several measurements carry similar information. PCA can summarize this overlap.

### [Where a line misses the pattern](../../figures/module_04a_curvature.png) · notebook section 1

We flag a pair when adding a squared term raises R² by at least ten percentage points on the observed fruit. R² measures the share of variation in the vertical variable explained by the fit. We put the earlier P13 column on the horizontal axis first, then check the reverse direction. The cutoff is an exploratory choice.

**Observation** · RR kurtosis tends to rise at both ends of the RR skewness range.\
**Statistical evidence** · A line explains 24.1% of the variation in RR kurtosis and a quadratic curve explains 66.2%. In P13 order, 16 of 78 pairs meet the cutoff, nine involving kurtosis. Counting each pair once if either direction qualifies gives 18.\
**Conclusion** · A linear summary can miss curved relationships even after transformation. The two R² values describe this pair alone.

### Variance inflation · notebook section 1

**Observation** · Regressing each predictor on the others reveals more overlap for channel means than for width.\
**Statistical evidence** · The largest variance inflation factor (VIF) is 47.85 for raw mean RR and 45.86 for transformed mean RG. For transformed width it is 1.95.\
**Conclusion** · High VIFs make individual regression coefficients harder to estimate precisely. We evaluate prediction separately.

### [Variance by component](../../figures/module_04a_variance.csv) · notebook section 2

**Observation** · The eigenvalues, which measure variance on each axis, decrease sharply. Total variance can hide poor reconstruction of width.\
**Statistical evidence** · The first three eigenvalues are 8.474, 1.717 and 1.087. Two PCs capture 78.39% overall and 27.77% of width variance. Three capture 86.75% overall and 86.05% of width variance.\
**Conclusion** · PC3 adds 8.36 percentage points overall but 58.28 points for width. [Variance retained and lost](../../figures/module_04a_variance.png)

### [Cumulative variance](../../figures/module_04a_cumulative.png) · slide 8

**Observation** · The first four components reach our descriptive benchmark.\
**Statistical evidence** · One component captures 65.18% of predictor variance. Three capture 86.75% and four capture 90.78%, leaving 9.22% unexplained.\
**Conclusion** · We use four as the shortest summary reaching 90%. This is a practical choice for describing the measurements.

### [Scree plot and parallel analysis](../../figures/module_04a_scree.png) · notebook section 3

**Observation** · A scree plot orders the eigenvalues. Kaiser keeps those above one. Parallel analysis compares them with the same ranks in independent random data.\
**Statistical evidence** · PC3 has eigenvalue 1.087, below the 95th percentile of 1.143 from 2,000 simulations. PC4 has eigenvalue 0.523.\
**Conclusion** · Kaiser suggests three and parallel analysis two. Neither rule identifies four as the number of underlying dimensions. We examine what an extra component preserves.

### Shuffling the measured values · notebook section 3

**Observation** · Shuffling each column independently preserves its distribution while breaking the original pairing of measurements.\
**Statistical evidence** · Across 2,000 shuffles the PC3 cutoff is 1.146, close to the normal reference of 1.143 and above the observed 1.087.\
**Conclusion** · Both versions of parallel analysis support the first two components. We use the 90% target and width reconstruction to judge a practical summary.

### [Component loadings](../../figures/module_04a_loadings.csv) · notebook section 4

**Observation** · A coefficient weights a measurement in a score. A correlation loading measures how strongly the score tracks that measurement.\
**Statistical evidence** · Channel means correlate 0.906 to 0.932 with PC1. Spread RG correlates 0.602 with PC2. PC3 correlates 0.763 with width and 0.416 with RB kurtosis. PC4 contrasts RR kurtosis (0.428) with width (−0.311).\
**Conclusion** · In the pooled sample, PC1 describes colour level and PC2 describes variation in intensity within a fruit. PC3 combines width with some colour variation. PC4 mixes smaller effects.

### Do ranks change the components? · notebook section 4

**Observation** · We ranked the fruit separately for each measurement and repeated PCA on these ranks (Spearman PCA). The strongest loading on each of the first four PCs stayed with the same measurement, including width on PC3.\
**Statistical evidence** · Four PCs capture 90.78% of the transformed variation and 90.87% of the rank variation. After aligning signs, corresponding fruit scores correlate from 0.971 to 0.996. The largest loading change was RR kurtosis on PC2, from −0.360 to −0.464.\
**Conclusion** · We keep the original four-component summary. Ranks capture trends that go in one direction, so the U-shaped relationship between RR skewness and kurtosis can still be missed.

### [What PC4 adds](../../figures/module_04a_loadings.png) · notebook section 4

**Observation** · A squared correlation loading measures the share of a variable’s variance captured by one PC. These shares add because the scores are uncorrelated.\
**Statistical evidence** · PC4 adds 18.3 percentage points for RR kurtosis and 9.7 for width, compared with 4.02 overall.\
**Conclusion** · The fourth component is especially useful for preserving these two measurements.

### PCA sensitivity · notebook section 4

**Observation** · We refitted the transformation and PCA after omitting the 11 flagged fruit and, separately, after restoring the fruit excluded during cleaning.\
**Statistical evidence** · Four components retain 90.78% in the main sample, 90.95% in the 886 unflagged fruit and 90.51% with all 898 fruit. Three remain below 90% each time.\
**Conclusion** · The descriptive choice is unchanged in both checks.

### Do the directions change? · notebook section 4

We compare each new direction with the PC of the same rank in the main analysis. We use the absolute cosine, which equals one for identical directions even if the sign flips. We resample fruit with replacement within each cultivar, hold the transformation fixed and refit correlation PCA on each sample.

**Observation** · The four directions are stable when we resample fruit or omit the flagged observations. The transformation affects the later directions more.\
**Statistical evidence** · Across 2,000 resamples, median similarities range from 0.9934 to 0.9999. PC4 has the lowest fifth percentile at 0.9758. Removing the 11 flagged fruit gives similarities above 0.998. With standardization alone the similarities are 0.9985, 0.8316, 0.8092 and 0.8627 for PC1–PC4.\
**Conclusion** · The first direction changes very little. The meanings of PC2–PC4 depend on how the measurements are transformed.

### Does PC3 describe width within cultivars? · notebook section 4

We subtract each cultivar’s mean from each transformed measurement, then standardize the deviations across all fruit and run one correlation PCA. This compares fruit with their own cultivar average. We use absolute correlations to identify which score tracks width most closely.

**Observation** · Across all fruit, width is most closely associated with PC3 after Yeo–Johnson and with PC2 after standardization alone. Removing cultivar averages gives width almost an axis of its own on PC4.\
**Statistical evidence** · The strongest width correlations in those three analyses are 0.763, 0.601 and 0.987. Four PCs retain 90.8% in the main analysis and 81.5% of the standardized within-cultivar variation. Six PCs reach 90% in the latter analysis.\
**Conclusion** · We describe all fruit together, so differences between cultivars are part of the variation we want to keep. We interpret PC3 as a width and colour component for the pooled sample.

### [Cultivar overlap](../../figures/module_04a_scores.png) · notebook section 5

**Observation** · Rotana tends to score higher than Dokol on PC3 and lower on PC4. Several cultivars overlap. We added cultivar labels after fitting PCA.\
**Statistical evidence** · PC1 with PC3 displays 73.55% of the variation, PC1 with PC4 displays 69.21% and PC3 with PC4 displays 12.39%.\
**Conclusion** · Each plane shows a different part of the variation. The last view alone omits most of it.

### Two fruit with similar first scores · notebook section 6

**Observation** · The circled Dokol and Rotana fruit have similar first two scores but different widths.\
**Statistical evidence** · For the 348-pixel Dokol fruit, reconstructed width changes from 361 to 355 pixels with PC4. For the 542-pixel Rotana fruit it changes from 497 to 530.\
**Conclusion** · The extra component corrects the two estimates in opposite directions. We check all fruit to assess the size of this benefit.

### [Width reconstruction](../../figures/module_04a_width.png) · notebook section 6

**Observation** · Adding PC4 brings reconstructed widths closer to the original measurements for most fruit.\
**Statistical evidence** · Mean absolute error drops from 34.3 to 18.7 pixels, a 45.5% reduction. Reconstruction improves for 648 of 897 fruit.\
**Conclusion** · Four PCs preserve width better. Width was already an input, so this measures compression quality.

## PCR · Predicting fruit length

Principal components regression (PCR) fits ordinary least squares (OLS) to the first *k* scores. OLS minimizes squared errors on the training fruit. We predicted `MAJOR_AXIS` in pixels from `clean_raw.csv` using five shuffled folds stratified by cultivar. Within each outer training set, five inner folds selected *k* from 1 to 13 by the lowest pooled root mean squared error (RMSE). Every training split refitted Yeo–Johnson, standardization and PCA. All methods used the same held-out fruit.

RMSE is the square root of the average squared error. It gives extra weight to large misses. Mean absolute error (MAE) averages the size of the misses. Both are in pixels. Held-out R² compares squared prediction errors with total variation around the observed mean.

### [Cross-validation table](../../figures/module_04a_pcr.csv) · notebook section 7

**Observation** · All five training sets selected all 13 components.\
**Statistical evidence** · Selected PCR gives RMSE 64.66 pixels, MAE 50.68 and held-out R² 0.796. The training mean gives RMSE 143.24. Averaging fold RMSEs gives 64.62 for selected PCR, matching the earlier audit.\
**Conclusion** · We report pooled error so each held-out fruit contributes equally. The selected model gives no dimension reduction.

### [Error by component count](../../figures/pca_and_pcr.png) · notebook section 7

**Observation** · Prediction continues improving after cumulative variance starts to flatten.\
**Statistical evidence** · Three PCs give RMSE 95.06 pixels, four give 86.52, five give 71.10 and all 13 give 64.66.\
**Conclusion** · Components with relatively little variance still contain information about length. The fixed-count curve illustrates the trade-off. Nested validation evaluates the selection rule.

### [Regression comparisons](../../figures/module_04a_pcr_comparison.png) · slide 9

**Observation** · The raw models isolate the contribution of colour. The two transformed models isolate the effect of rotating the predictors.\
**Statistical evidence** · Width alone gives RMSE 95.05 pixels and raw OLS with colour gives 67.29. Full PCR and transformed OLS both give 64.66, agreeing on each held-out fruit to numerical precision.\
**Conclusion** · Adding colour helped overall. The modest further gain came from the transformation. With all axes retained, rotation leaves the fitted linear predictions unchanged.

### Errors by cultivar · notebook section 7

**Observation** · PCR improves on width alone for Berhi, Dokol, Iraqi and Safavi. Width alone does better for Deglet, Rotana and Sogay.\
**Statistical evidence** · Safavi RMSE falls from 150.25 to 74.69 pixels. Deglet rises from 55.41 to 62.28. PCR still overestimates Iraqi length by 53.17 pixels on average.\
**Conclusion** · The gain varies by cultivar. These are descriptive comparisons of the same pooled models.

### [How much of the colour gain is the cultivar?](../../figures/module_04a_baseline.csv) · notebook section 7

The baseline predicts each cultivar's average length from the training fruit. All five models are OLS on the original units with the same outer folds.

**Observation** · Knowing only the cultivar predicts length better than width with colour. Once the cultivar and width are known, colour adds very little.\
**Statistical evidence** · Held-out RMSE is 95.05 pixels for width, 67.29 for width with colour, 62.76 for the cultivar alone, 56.17 for cultivar with width and 55.28 for all three. Colour lowers the error by 27.76 pixels when the cultivar is unknown and by 0.89 pixels when the cultivar and width are known.\
**Conclusion** · Colour improves length prediction when the cultivar is unknown, mostly because it carries information about the cultivar. The cultivar name alone also beats selected PCR (64.66 pixels), which does not use it.

### [Which colour group helps?](../../figures/module_04a_colour_groups.png) · notebook section 7

**Observation** · Each colour group improves on width alone. Skewness helps most. Once the cultivar is known, the groups add little or nothing.\
**Statistical evidence** · Held-out RMSE is 95.05 pixels for width. Adding skewness gives 70.00, level 75.53, spread 76.12 and kurtosis 77.16. With cultivar and width (56.17), adding level gives 55.16 and the other three groups give 56.26 to 56.38.\
**Conclusion** · Each group is three measurements, one per channel. The groups overlap, so their gains do not add up. A better prediction does not mean that colour causes length.

### Errors by predicted size · notebook section 8

**Observation** · Observed minus predicted length varies systematically across five equally populated prediction bands.\
**Statistical evidence** · Mean error is −0.08 pixels overall, +39.0 in the middle fifth and −30.5 in the highest fifth.\
**Conclusion** · The model tends to underestimate the middle and overestimate the top of the range. The overall mean hides these errors.

### [Residual plots](../../figures/module_04a_pcr_errors.png) · notebook section 8

**Observation** · The band means curve and the cloud changes width.\
**Statistical evidence** · Error standard deviations range from 46.8 to 66.9 pixels.\
**Conclusion** · The plots suggest nonlinearity and unequal error variance. We use held-out performance and avoid assuming constant precision across all fruit sizes.

### PCR sensitivity · notebook section 9

**Observation** · Omitting flagged fruit leaves the main result unchanged. Restoring the fruit with width 2.28 pixels changes the selected counts and reverses the comparison with raw OLS.\
**Statistical evidence** · Without flagged fruit all folds still select 13 PCs, with RMSE 64.57 pixels. With the excluded fruit restored, selected PCR gives 84.36 and raw OLS gives 79.74.\
**Conclusion** · The gain is sensitive to an implausible measurement. Module 01 excluded this fruit on measurement grounds before fitting the model.

### Influence of the restored fruit · notebook section 9

**Observation** · PCR predicts an impossible negative length for that fruit.\
**Statistical evidence** · It accounts for 32.1% of selected PCR’s squared error. Within the restored run, RMSE on the other fruit is 69.57 for PCR and 70.21 for raw OLS.\
**Conclusion** · That single miss drives the reversal. Its effect on the training fits and the changed folds remains even when we omit its error.

### Baseline sensitivity · notebook section 9

**Observation** · The baseline conclusion holds in both checks.\
**Statistical evidence** · The cultivar alone gives 62.96 pixels without flagged fruit and 63.83 with the excluded fruit restored, below width with colour (67.04 and 79.74). Adding colour to cultivar and width changes the error from 56.24 to 55.18 and from 62.36 to 62.85.\
**Conclusion** · Colour adds about a pixel or less once the cultivar and width are known.

### Colour group sensitivity · notebook section 9

**Observation** · Skewness stays the best group in both checks.\
**Statistical evidence** · Width with skewness gives 70.31 pixels without flagged fruit and 78.09 with the excluded fruit restored, against 95.41 and 100.44 for width alone.\
**Conclusion** · The leading group does not depend on these fruit. The order of the other groups changes when the excluded fruit is restored.

## Module conclusion

Four components capture 90.78% of the pooled variation and preserve width more closely than three. Width is most strongly related to PC3 overall and to PC4 after we remove cultivar averages. For length prediction, every training set selected all 13 components. Full PCR matched transformed OLS at 64.66 pixels RMSE, with no reduction in dimension. Colour improves length prediction when the cultivar is unknown, mostly because it carries information about the cultivar. The improvement over width alone varies by cultivar, and errors also depend on predicted size.

## Limitations

The RR example shows that a linear summary misses some curvature. The weights of PC2–PC4 also depend on the transformation. Twelve of the 13 inputs describe colour, giving it substantial influence even after standardization. The 90% benchmark depends on the purpose of the summary. There are no tree, lot or imaging-batch identifiers. We cannot check independence or estimate performance on an entirely new batch from these random folds.

## References

- STAT 467, lecture note 12 on principal components, scores and selection.
- Koklu, M., Kursun, R., Taspinar, Y. S. and Cinar, I. (2021). [Classification of Date Fruits into Genetic Varieties Using Image Analysis](https://doi.org/10.1155/2021/4793293). *Mathematical Problems in Engineering*, 4793293. Figure 3 and Tables 1–3.
- Kaiser, H. F. and Rice, J. (1974). Little Jiffy, Mark IV. *Educational and Psychological Measurement*, 34, 111–117. [KMO calculation](https://rdrr.io/cran/psych/man/KMO.html).
- Horn, J. L. (1965). A rationale and test for the number of factors in factor analysis. *Psychometrika*, 30, 179–185. We used the 95th-percentile variant of parallel analysis.
- Pedregosa, F. et al. (2011). [Scikit-learn: Machine Learning in Python](https://jmlr.org/papers/v12/pedregosa11a.html). *Journal of Machine Learning Research*, 12, 2825–2830. Software versions are recorded in `uv.lock`.

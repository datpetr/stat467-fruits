# Module 02 conclusion: Exploratory data analysis

Owner: Sam. Status: done, awaiting review.

## Objective

Identify size and colour measurements that may help predict fruit length (`MAJOR_AXIS`) and compare their relationships within cultivars.

## Definitions

- Pearson correlation measures the strength and direction of a linear association on a scale from −1 to 1.
- A boxplot shows the median, middle half, and typical range of a distribution. The overlaid points show individual fruit.
- A correlation heatmap uses colour to show the strength and sign of pairwise correlations.
- The variance inflation factor (VIF) measures how much overlap with the other predictors inflates the variance of a regression coefficient.

## Results

### Variable summary

**Observation.** The transformation reduces pooled asymmetry across the predictors.

**Statistical evidence.** The largest absolute predictor skew falls from 4.457 to 0.303. Mean fruit length is 750.3 px, with a standard deviation of 143.3 px.

**Conclusion.** Module 03a should assess the shape of the distributions within each cultivar.

### Correlations with fruit length

**Observation.** Width has the strongest pooled linear association with length. Some associations change direction within cultivars.

**Statistical evidence.** The width–length correlation is 0.749 pooled, 0.808 in Dokol, 0.084 in Iraqi and 0.109 in Safavi. Mean RG correlates with length at −0.552 pooled and +0.287 in Berhi. The full matrices show that mean RR and mean RG remain strongly correlated within cultivars, with raw correlations from 0.875 to 0.978.

**Conclusion.** Compare held-out length predictions against a width-only baseline and check errors by cultivar. Use held-out errors to assess the added predictive value of colour.

### Top correlated pairs and VIFs

**Observation.** Strong predictor overlap persists after transformation.

**Statistical evidence.** Mean RR and mean RG have the strongest pooled predictor correlation, 0.977 raw and 0.982 transformed. Fifteen pairs have an absolute correlation above 0.8 on each scale. The highest VIF is 47.85 for mean RR on the original scale and 45.86 for mean RG after transformation.

**Conclusion.** The overlap motivates PCA and an out-of-sample comparison of PCR with ordinary least squares.

### Distributions by cultivar

**Observation.** Cultivars show different size and colour profiles, with overlap on individual measurements.

**Statistical evidence.** Median length is 545.5 px for Dokol and 883.5 px for Safavi. Median RR intensity is 127.4 for Dokol and 50.7 for Safavi.

**Conclusion.** Typical length differs by cultivar, so check prediction error by cultivar.

### Cultivar counts and area

**Observation.** Sample sizes vary by cultivar, and pixel area spans a broad range.

**Statistical evidence.** Berhi has 65 fruit and Dokol has 204. Area ranges from 60,039 to 546,063 pixels, with 896 distinct counts.

**Conclusion.** Classification should use stratified splits and report performance by cultivar.

## Robustness

**Observation.** Predictor overlap persists without the flagged fruit. Restoring the removed size measurement particularly affects the area range.

**Statistical evidence.** Without flagged fruit, the strongest transformed correlation still rounds to 0.982, the number of pairs above 0.8 goes from 15 to 16, and pooled length–width correlation changes from 0.749 to 0.746. Restoring the removed measurement changes pooled length–width correlation to 0.721 and Safavi's from 0.109 to −0.178. Minimum area drops from 60,039 to 1,987 pixels.

**Conclusion.** The pooled length–width association and predictor overlap persist. The excluded fruit affects the area range and the length–width association within Safavi.

## Module conclusion

Width is the strongest pooled correlate of fruit length, but the association varies widely across cultivars. Colour correlations with length can change direction within a cultivar, so use held-out errors to assess whether colour improves prediction over width alone. Fifteen predictor pairs have absolute correlation above 0.8 after transformation, motivating a comparison of principal component regression with ordinary least squares on the same inputs. Report error in pixels and assess it by cultivar.

## Limitations

Pooled correlations can reflect both within-cultivar and between-cultivar patterns. The data have no tree, lot or imaging-batch identifiers, so independence across fruit and generalization to new batches cannot be assessed here.

## Reference

Koklu, M., Kursun, R., Taspinar, Y. S., and Cinar, I. (2021). Classification of date fruits into genetic varieties using image analysis. *Mathematical Problems in Engineering*, article 4793293. [Article](https://doi.org/10.1155/2021/4793293)

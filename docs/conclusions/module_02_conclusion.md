# Module 02 conclusion: Exploratory data analysis

Owner: Sam. Status: done, awaiting review.

## Objective

Describe variation in fruit size and colour, and identify questions for the later modules.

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

### Correlation heatmap

**Observation.** The colour-channel means move together.

**Statistical evidence.** Mean RR and mean RG have the strongest Pearson correlation, 0.977 on the original scale and 0.982 after transformation.

**Conclusion.** Several colour measurements carry overlapping information.

### Top correlated pairs and VIFs

**Observation.** Strong predictor overlap persists after transformation.

**Statistical evidence.** Fifteen pairs have an absolute correlation above 0.8 on each scale. The highest VIF is 47.85 for mean RR on the original scale and 45.86 for mean RG after transformation.

**Conclusion.** The overlap motivates PCA and an out-of-sample comparison of PCR with ordinary least squares.

### Distributions by cultivar

**Observation.** Cultivars show different size and colour profiles, with overlap on individual measurements.

**Statistical evidence.** Median length is 545.5 px for Dokol and 883.5 px for Safavi. Median RR intensity is 127.4 for Dokol and 50.7 for Safavi.

**Conclusion.** Comparing multiple measurements together can capture cultivar differences that are harder to see in one measurement.

### Cultivar counts and area

**Observation.** Sample sizes vary by cultivar, and pixel area spans a broad range.

**Statistical evidence.** Berhi has 65 fruit and Dokol has 204. Area ranges from 60,039 to 546,063 pixels, with 896 distinct counts.

**Conclusion.** Classification should use stratified splits and report performance by cultivar.

## Robustness

**Observation.** Predictor overlap persists without the flagged fruit. Restoring the removed size measurement particularly affects the area range.

**Statistical evidence.** Without flagged fruit, the strongest transformed correlation still rounds to 0.982, and the number of pairs above 0.8 goes from 15 to 16. With the removed measurement restored from the cleaning log, mean length moves from 750.3 to 750.8 px, the length–width correlation drops from 0.749 to 0.721, and minimum area drops from 60,039 to 1,987 pixels.

**Conclusion.** The conclusions about strong predictor overlap and typical length hold. The area range and the length–width association are sensitive to the removed measurement.

## Module conclusion

The cleaned data show clear differences in typical fruit size and colour across cultivars. Fifteen predictor pairs have absolute correlation above 0.8 after transformation, supporting the use of methods that summarize overlapping measurements. Cultivar sample sizes range from 65 to 204, motivating stratified evaluation and results by cultivar. The notebook ends with six questions for the later modules.

## Limitations

Pooled correlations can reflect both within-cultivar and between-cultivar patterns. The data have no tree, lot or imaging-batch identifiers, so independence across fruit and generalization to new batches cannot be assessed here.

## Reference

Koklu, M., Kursun, R., Taspinar, Y. S., and Cinar, I. (2021). Classification of date fruits into genetic varieties using image analysis. *Mathematical Problems in Engineering*, article 4793293. [Article](https://doi.org/10.1155/2021/4793293)

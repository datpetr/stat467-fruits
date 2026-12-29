# Glossary (terms used on slides)

The grading rewards technical terms that are well defined. Suggested: add each term with one or two plain sentences when a module is finished.

| Term | Plain definition |
|---|---|
| Hotelling's $T^2$ | multivariate version of the t-test for a mean vector |
| MANOVA | tests whether several groups have the same mean vector |
| Pillai's trace | MANOVA statistic that is less sensitive than the others to unequal covariances |
| Principal component analysis (PCA) | combines measurements into uncorrelated variables called principal components. Each successive component captures as much remaining variance as possible |
| Principal component and score | a component is a weighted sum of the measurements. A score is its value for one fruit |
| Eigenvalue | the variance carried by one component |
| Cumulative explained variance | the share of all predictor variation captured by the components kept together |
| Scree plot and Kaiser rule | the plot orders eigenvalues from large to small. On a correlation matrix Kaiser keeps eigenvalues above one |
| Correlation loading | the correlation between a measurement and a component score. Its square gives the share of that measurement’s variance the component captures |
| Width reconstruction | approximate the input width from retained scores and convert the result back to pixels |
| Ordinary least squares (OLS) | fits a linear regression by minimizing the sum of squared training errors |
| Principal components regression (PCR) | uses the first few or all component scores as the predictors in a linear regression |
| Nested cross-validation | inner training splits select the number of components. Outer held-out fruit measure prediction error |
| Residual | observed length minus predicted length. A positive value means the prediction was too low |
| Root mean squared error (RMSE) | the square root of the average squared error. Large misses carry extra weight. Here the units are pixels |
| Mean absolute error (MAE) | the average size of the errors, ignoring their sign |
| Parallel analysis | keeps components whose eigenvalue exceeds what random data would give |
| Pooled PCA | combines fruit from all cultivars so differences in cultivar averages contribute to the variation |
| Within-cultivar centering | subtract each cultivar’s own average for every measurement. The remaining values show how each fruit differs from its cultivar average |
| KMO index | compares ordinary correlations with the correlations left after accounting for other measurements. A value near one suggests a shared pattern |
| Quadratic fit | adds a squared term to a straight line so that the fitted relationship can bend |
| Axis similarity | the absolute cosine compares two sets of component weights. One means the same direction even if the signs are reversed |
| Cross-validation | repeated train/test splits to estimate accuracy on new data |
| Leakage | a predictor that is calculated from the target, or is not available when predicting |
| Bootstrap | resampling the data with replacement to see how much a result varies by chance |
| Confidence interval (simultaneous) | a range of plausible values for a true mean; simultaneous ranges are right together for all variables |
| Confidence region | the set of mean vectors the data do not rule out; for several means together it is an ellipsoid |
| Bonferroni interval | splits the 5% error between a few intervals so that they hold together |
| Separate-covariance test | compares means while letting each group have its own spread |
| Eta squared | the share of a variable's variation explained by the group |
| Welch ANOVA | compares the means of several groups without assuming equal spread |
| Holm correction | adjusts many p-values so the chance of any false alarm stays at 5% |
| Mahalanobis distance | distance between two means measured in units of the spread inside the groups |
| Cultivar | a cultivated variety of a plant; here the 7 kinds of date fruit (`Class`) |
| Boxplot | shows the median, middle half, and typical range of a distribution |
| Pearson correlation | strength and direction of a linear association, on a scale from −1 to 1 |
| Partial correlation | the linear association left between two variables after removing the linear effect of a third, here width |
| Spearman correlation | Pearson correlation of the ranks. It measures how consistently one variable rises or falls as the other increases |
| Variance inflation factor (VIF) | how much overlap with other predictors inflates the variance of a regression coefficient |
| Colour channels RR, RG, RB | three colour measurements of the fruit image; the source paper does not define the letters (probably red, green, blue) |
| Q–Q plot | compares observed quantiles with those expected under a reference distribution |
| Joint normality | every linear combination of the variables follows a normal distribution |
| Henze–Zirkler test | checks whether several variables together follow a joint normal distribution. A small p-value means they do not |
| Levene's test | checks whether one variable has the same spread in every group. We measure spread from each group's median, which makes the test less sensitive to non-normal data |
| Box's M | tests whether groups have the same covariance matrix, which describes their spread and how their variables vary together |

## Cultivar names (ours and the source paper's)

| Our data | Koklu et al. (2021) |
|---|---|
| Berhi | Barhee |
| Deglet | Deglet Nour |
| Dokol | Sukkary |
| Iraqi | Rotab Mozafati |
| Rotana | Ruthana |
| Safavi | Safawi |
| Sogay | Sagai |

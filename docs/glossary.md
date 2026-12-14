# Glossary (terms used on slides)

The grading rewards technical terms that are well defined. Suggested: add each term with one or two plain sentences when a module is finished.

| Term | Plain definition |
|---|---|
| Hotelling's $T^2$ | multivariate version of the t-test for a mean vector |
| MANOVA | tests whether several groups have the same mean vector |
| Pillai's trace | MANOVA statistic that is less sensitive than the others to unequal covariances |
| Principal component | a new variable that is a weighted sum of the original ones and carries as much variance as possible |
| Parallel analysis | keeps components whose eigenvalue exceeds what random data would give |
| Factor analysis | models the correlations by a few hidden factors |
| Rotation (varimax, promax) | turns the factors to make the loadings easier to read |
| LDA / QDA | classify by distance to group means with equal / unequal covariance matrices |
| Cross-validation | repeated train/test splits to estimate accuracy on new data |
| Silhouette | how well each point fits its own cluster compared with the nearest other cluster |
| Adjusted Rand index | agreement between two groupings, 0 = chance, 1 = identical |
| Canonical correlation | correlation between the best linear combinations of two sets of variables |
| Leakage | a predictor that is calculated from the target, or is not available when predicting |
| Bootstrap | resampling the data with replacement to see how much a result varies by chance |
| k-means | splits the data into k groups, each fruit joining the nearest group centre |
| Bootstrap stability | whether the same clusters appear when the data are resampled |
| Confidence interval (simultaneous) | a range of plausible values for a true mean; simultaneous ranges are right together for all variables |
| Separate-covariance test | compares means while letting each group have its own spread |
| Eta squared | the share of a variable's variation explained by the group |
| Welch ANOVA | compares the means of several groups without assuming equal spread |
| Holm correction | adjusts many p-values so the chance of any false alarm stays at 5% |
| Mahalanobis distance | distance between two means measured in units of the spread inside the groups |
| Main group and subtype | a main group is one of the two big clusters (light, dark fruit); a subtype is a weaker split inside one of them |
| Cultivar | a cultivated variety of a plant; here the 7 kinds of date fruit (`Class`) |
| Boxplot | shows the median, middle half, and typical range of a distribution |
| Pearson correlation | strength and direction of a linear association, on a scale from −1 to 1 |
| Variance inflation factor (VIF) | how much overlap with other predictors inflates the variance of a regression coefficient |
| Colour channels RR, RG, RB | three colour measurements of the fruit image; the source paper does not define the letters (probably red, green, blue) |
| Q–Q plot | compares observed quantiles with those expected under a reference distribution |
| Joint normality | every linear combination of the variables follows a normal distribution |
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

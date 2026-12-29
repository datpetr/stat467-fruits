# Module 03a · Distributional assumptions

Owner: Sam. Status: done, awaiting Petr's review and group explain-back.

## Objective

Check whether the 13 predictors are jointly normal within date cultivars and whether the cultivars share a covariance matrix. Use the results to guide inference in Module 03b.

## Definitions

- **Shapiro–Wilk** checks the shape of one variable against a normal distribution.
- **Q–Q plot** compares observed quantiles with quantiles expected under a reference distribution. Points near the diagonal agree with the reference.
- **Mardia's tests** assess multivariate skewness and kurtosis. Skewness measures asymmetry, and excess kurtosis measures tail weight relative to a normal distribution.
- **Henze–Zirkler** measures how far the joint distribution is from multivariate normality.
- **Squared Mahalanobis distance** measures how far a fruit is from its cultivar centre, accounting for the variables' spreads and correlations.
- **Covariance condition number** is the ratio of the largest variance to the smallest variance across directions. A large value indicates that estimates involving the inverse covariance can be sensitive to small changes in the data.
- **Box's M** compares covariance matrices across cultivars. **Median-centred Levene** compares the variance of one variable across cultivars.

## Results

Source for all results: `notebooks/module_03a_assumptions.ipynb`.

### Univariate normality and normal Q–Q plots (§1)

**Observation.** The transformation reduced the largest absolute skew and excess kurtosis within every cultivar. In Safavi, the low tail of transformed RG intensity kurtosis still bends away from the normal Q–Q line.

**Statistical evidence.** That predictor has skew −1.727, excess kurtosis 7.121 and Shapiro–Wilk W = 0.900 (p < 0.001). Shapiro–Wilk rejects for 9 of the 13 transformed Safavi predictors at the nominal 5% level.

**Conclusion.** The transformation improved the marginal distributions, and Safavi still shows substantial departure from normality.

### Skewness of individual variables (§1, `figures/individual_skewness.png`)

**Observation.** The extreme skewness values disappear after the transformation, while moderate skewness often stays about the same.

**Statistical evidence.** Of 91 cases (13 predictors in 7 cultivars), those with an absolute skew above 1 fall from 16 to 4: two in Safavi, one in Iraqi and one in Berhi. Shapiro–Wilk rejections fall from 40 to 29. The absolute skew gets smaller in 47 of the 91 cases.

**Conclusion.** The transformation removes the most extreme asymmetry. It does not make every predictor normal within every cultivar.

### Mardia and Henze–Zirkler tests (§2)

**Observation.** Joint normality remains unsupported across cultivars after transformation.

**Statistical evidence.** On the transformed scale, Mardia's skewness test and Henze–Zirkler both reject in all seven cultivars (all p < 0.001). Mardia's kurtosis test rejects in four cultivars and has its largest z in Safavi (32.470). The transformed covariance condition numbers range from about 383 to 911.

**Conclusion.** Use the diagnostic plots and resampling evidence when interpreting mean-vector tests.

### Mahalanobis Q–Q plot (§2, `figures/mvn_qq.png`; slide version `figures/joint_normality.png`)

**Observation.** The upper-tail departures are smaller after transformation in most cultivars and remain particularly visible in Safavi.

**Statistical evidence.** The largest squared distance falls from 169.86 to 117.49 in Safavi and from 120.58 to 53.95 in Dokol.

**Conclusion.** Some fruit remain much farther from their cultivar centre than the normal reference suggests.

### Box's M and Levene (§3)

**Observation.** Covariance differences persist after transformation, with large spread differences for individual intensity variables.

**Statistical evidence.** Box's corrected χ² = 4,738.99 (546 df, p < 0.001). Median-centred Levene rejects for 12 of 13 transformed predictors after Holm adjustment, and the largest cultivar SD of mean RR intensity is 2.80 times the smallest.

**Conclusion.** Use separate covariance estimates for the cultivars.

### Sensitivity to unusual fruit (§4)

**Observation.** Neither removing the flagged fruit nor restoring the excluded Safavi fruit changes the joint tests. Restoring the excluded Safavi fruit strongly changes the shape of its raw width distribution.

**Statistical evidence.** Without the flagged fruit, Henze–Zirkler still rejects in all seven cultivars, Box's corrected χ² is 4,549.34 (p < 0.001), and Levene rejects for 11 predictors instead of 12 because transformed width no longer differs significantly in spread. With the excluded fruit restored, Henze–Zirkler rejects in all seven cultivars, Box's corrected χ² is 4,977.53 (p < 0.001) and Levene rejects for 12. Restoring the excluded width moves Safavi skew from 0.195 to −4.140, and raw width still differs in variance across cultivars (Levene p = 0.010).

**Conclusion.** The joint-normality and covariance conclusions are unchanged in both checks. The evidence for unequal spread in width alone is weaker, because it depends on the flagged fruit.

## Module conclusion

Joint normality remains unsupported after transformation, including in Safavi, where the transformed distance plot still has a pronounced upper tail. The central limit theorem motivates approximate inference for means, and a within-cultivar bootstrap checks it because the smallest cultivar has 65 fruit for 13 predictors and heavy tails remain. Box's M and the median-centred Levene tests support separate covariance estimates, with a null-centred within-cultivar bootstrap for differences in mean vectors. For Module 03b, report Pillai's trace as the course MANOVA statistic and use the bootstrapped Wald test to support the inference.

## Limitations

- Box's M is sensitive to non-normality. The median-centred Levene tests corroborate differences in individual spreads.
- Squared distances use the centre and covariance estimated from the same fruit. The chi-square line is an approximate visual reference.
- The data have no tree, lot or imaging-batch identifiers, so independence cannot be checked.

## References

- Mardia, K. V. (1970). Measures of multivariate skewness and kurtosis with applications. *Biometrika*, 57(3), 519–530. [Paper](https://doi.org/10.1093/biomet/57.3.519)
- Henze, N., & Zirkler, B. (1990). A class of invariant consistent tests for multivariate normality. *Communications in Statistics—Theory and Methods*, 19(10), 3595–3617. [Paper](https://doi.org/10.1080/03610929008830400)
- Box, G. E. P. (1949). A general distribution theory for a class of likelihood criteria. *Biometrika*, 36(3–4), 317–346. [Paper](https://doi.org/10.1093/biomet/36.3-4.317)

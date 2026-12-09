# Module 01 conclusion: Data cleaning

Owner: Petr. Status: done, awaiting review (notebook `notebooks/module_01_data_cleaning.ipynb`, run 2026-12-09). Open: D06 (predictor set).

## Objective
Produce one trusted cleaned file that every other module can read.

## Definitions
One sentence for each technical term used below.
- Yeo-Johnson transform: a power transform with one parameter per variable that makes it closer to symmetric; it also works with zeros and negative values.
- Z-score: a value minus the mean, divided by the standard deviation.
- Skewness: how lopsided a distribution is; 0 is symmetric, positive means a long right tail.
- Excess kurtosis: how heavy the tails are compared with a normal distribution; 0 is normal.
- Variance inflation factor (VIF): how much a variable is explained by the other variables; large values mean duplicated information.
- Mahalanobis distance: distance of a fruit from the centre of all fruit that accounts for correlations; large values mean far from the others in the 13-variable space.
- Pixel: the unit of all length and area variables in this dataset.

## Results
Every number comes from the module 01 notebook.

### Data quality table (shape, missing values, duplicates, class counts)
**Observation:** no gaps, no repeated rows, seven unequal classes, and the file is sorted by class.

**Statistical evidence:** 898 x 35; 0 missing; 0 duplicate rows; DOKOL 204, SAFAVI 199, ROTANA 166, DEGLET 98, SOGAY 94, IRAQI 72, BERHI 65; `Class` forms exactly 7 runs in file order.

**Conclusion:** no imputation or de-duplication is needed; classification is judged against the majority-class baseline; every split or cross-validation must shuffle with `config.SEED`.

### Abnormal fruit (`MINOR_AXIS` 2.28 px) and its removal
**Observation:** one SAFAVI fruit (raw row 615) is a very thin object, 1222.7 px long and 2.28 px wide; its area matches an ellipse of those axes, so it is internally consistent but not a date fruit.

**Statistical evidence:** the next smallest MINOR_AXIS is 228.14 px; aspect ratio 535.5 against a maximum of 2.33 for the other fruit; area / ellipse area 0.91.

**Conclusion:** the whole object is wrong (not one cell), most likely a segmentation artifact, so the row is removed instead of imputed (D04); 897 rows remain; logged in `data/processed/cleaning_log.csv`. Other modules rerun key results with it kept.

### Variables kept and dropped, with the reason (`config.DROPPED`)
**Observation:** ALLdaub4 columns duplicate the Mean columns; Entropy columns are almost fully explained by other colour variables; five shape variables are tied to `MAJOR_AXIS`; eight shape variables are exact functions of AREA, PERIMETER, MAJOR_AXIS and MINOR_AXIS.

**Statistical evidence:** correlation with the ALLdaub4 copy 1.0; VIF of EntropyRR/RG/RB 257.5 / 316.6 / 90.0 (pilot 259.6 / 316.9 / 90.8, different variable set); |r| with MAJOR_AXIS: PERIMETER 0.965, SHAPEFACTOR_2 0.961, EQDIASQ 0.920, CONVEX_AREA 0.906, SHAPEFACTOR_1 0.823; formula check r = 1.00 (SHAPEFACTOR_1 0.999, SHAPEFACTOR_2 0.998).

**Conclusion:** the reasons hold (D03). No variable is dropped for being unrelated to `Class`, because selecting on the labels would bias tests and classifiers. SOLIDITY, EXTENT and SHAPEFACTOR_4 (|r| with MAJOR_AXIS 0.15, 0.29, 0.03) are not derivable from the other shape variables and could be added; P13 has one size variable against 12 colour variables. Open for the group (D06).

### Transform comparison, distributions and spread (`figures/dist_before_after.png`)
**Observation:** z-score and median/IQR leave the shape unchanged; Yeo-Johnson removes the heavy right tails of the Skew and Kurtosis variables; quantile-to-normal creates extreme values. The remaining non-normality is two-peaked size and mean variables (cultivar mixture) and unequal spread between cultivars.

**Statistical evidence:** max |skew| 4.457 (raw, z, median/IQR), 0.303 (Yeo-Johnson), 0.000 (quantile); extreme cells 486 / 486 / 486 / 0 / 26; LDA CV accuracy 0.912 / 0.912 / 0.912 / 0.926 / 0.894; k-means ARI with `Class` 0.528 raw, 0.457 z, 0.256 median/IQR, 0.493 Yeo-Johnson; |skew| smaller for 12 of 13 variables; KurtosisRB excess kurtosis 43.95 to -0.82; max |z| 3.84; within-class SD ratio up to 2.8 (MeanRR) and 2.7 (MeanRG); tail rule flags 0 variables.

**Conclusion:** the transform matters, the scaler does not for scale-invariant methods; Yeo-Johnson then z-score is kept, no second transform is needed. The Kurtosis exponents (about -1.1 to -1.8) are hard to interpret, so profiles use `clean_raw.csv`.

### Multivariate outliers and collinearity
**Observation:** 11 fruit are far from the centre, spread over five cultivars; the predictors are nearly linearly dependent.

**Statistical evidence:** 11 fruit beyond chi-square 0.999, 13 df (34.5); largest d2 69.8 (raw row 262, DOKOL); DOKOL 5, ROTANA 2, SOGAY 2, DEGLET 1, SAFAVI 1; max |r| 0.982; determinant of the correlation matrix 8.6e-10.

**Conclusion:** the 11 are kept and listed in `data/processed/flagged_outliers.csv` so every module drops the same fruit in its robustness rerun; the near-singular matrix is the reason for PCA, PCR and factor analysis.

## Module conclusion
The raw file is complete (898 x 35, no missing values, no duplicates) but sorted by class. One thin object (2.28 px wide, aspect ratio 535.5) is a measurement artifact and was removed, leaving 897 rows. The 19 variables kept out of P13 are excluded for structural reasons, not for their relation to `Class`. Yeo-Johnson plus z-score cuts the largest |skew| from 4.457 to 0.303 and gives the best LDA accuracy (0.926) of five options; the remaining issues are two-peaked variables and unequal spread between cultivars. Eleven multivariate outliers are kept and flagged. Four files are written in `data/processed/`.

## Assumptions checked and what was done when they failed
Heavy tails and skew: Yeo-Johnson. Normality itself is tested in module 03a. Unequal spread between cultivars is handled in 03a and 03b.

## Robustness (without outliers, without selected variables): unchanged or changed?
Cleaning itself: the abnormal fruit is documented, not imputed. The effect of keeping it and of dropping the 11 flagged fruit is checked in each module that uses the data (notably 04a PCR).

## Limitations
- The transform is fitted on all rows, so tests that use cross-validation carry a small leakage; the PCR module refits it inside each fold.
- SOLIDITY, EXTENT, SHAPEFACTOR_4 and CONVEX_AREA were not derivable from the other variables; the first three were left out without a decision by the group (D06).
- Lengths are in pixels, not in physical units.
- The raw file has no id column; a fruit is identified by its 0-based row position in `data/raw/dates.csv` (`raw_row`).

## References
- Yeo, I.-K., Johnson, R. A. (2000). A new family of power transformations to improve normality or symmetry. Biometrika 87(4), 954-959.
- Koklu M., Kursun R., Taspinar Y.S., Cinar I. (2021). Classification of date fruits into genetic varieties using image analysis. Mathematical Problems in Engineering, 4793293 (check before the final slide).
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, matplotlib (versions in `uv.lock`).

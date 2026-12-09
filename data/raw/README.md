# Raw data: Date Fruit

| | |
|---|---|
| File | `dates.csv` |
| Shape | 898 rows x 35 columns (34 attributes + `Class`) |
| Missing values / duplicate rows | 0 / 0 (checked 2026-12-09) |
| SHA-256 | `ddd7328448e937e91365a1314237b0e7748deb09f3978552ba54797970676862` |
| Source page | https://muratkoklu.com/datasets/ (Date Fruit dataset; the page lists 898 fruit, 7 classes, 34 attributes; it does not state class names, how features were obtained, or a licence) |
| Download link on that page | https://muratkoklu.com/datasets/vtdhnd06.php (file name and type not verified) |
| Paper | Koklu M., Kursun R., Taspinar Y.S., Cinar I. (2021). Classification of date fruits into genetic varieties using image analysis. Mathematical Problems in Engineering, article 4793293. https://doi.org/10.1155/2021/4793293 (check the reference before the final slide) |

## Columns (judged from the names; no codebook was read)
- Size and shape of the fruit outline (16): AREA, PERIMETER, MAJOR_AXIS, MINOR_AXIS, ECCENTRICITY, EQDIASQ, SOLIDITY, CONVEX_AREA, EXTENT, ASPECT_RATIO, ROUNDNESS, COMPACTNESS, SHAPEFACTOR_1 to 4. Lengths in pixels.
- Colour statistics (18): for each of three channels RR, RG, RB: Mean, StdDev, Skew, Kurtosis, Entropy, ALLdaub4.
- `Class`: BERHI 65, DEGLET 98, DOKOL 204, IRAQI 72, ROTANA 166, SAFAVI 199, SOGAY 94.

## Course requirement check (guideline: at least 10 continuous variables, some categorical and discrete)
- Continuous: the 13 predictors (see `docs/analysis_protocol.md`).
- Categorical: `Class` (7 cultivars).
- Discrete: `AREA` (pixel count, 897 distinct integers).

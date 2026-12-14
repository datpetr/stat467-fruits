# Module 06 conclusion: Clustering

Owner: Petr. Status: done, awaiting review (notebook `notebooks/module_06_clustering.ipynb`, run 2026-12-14).

## Objective
Find out whether natural groups exist without the cultivar labels and whether they match the cultivars.

## Definitions
One sentence for each technical term used below.
- Ward linkage: hierarchical clustering that merges the pair of clusters that increases within-cluster variance least.
- Cophenetic correlation: how well a dendrogram preserves the original distances.
- k-means: clustering into k groups around centres.
- Silhouette: how well each point fits its cluster compared with the nearest other cluster, from -1 to 1.
- Adjusted Rand index: agreement between two groupings; 0 is chance, 1 is identical.
- Bootstrap stability: how similar the clusters are when the data are resampled.
- Gaussian mixture: clustering that models each group as an ellipse-shaped cloud.

## Results
Every number comes from the module 06 notebook.

### Linkage methods and cophenetic correlations
**Observation:** single and average linkage cut off one fruit; Ward and complete give two usable groups.

**Statistical evidence:** cophenetic correlation: average 0.757, Ward 0.708, complete 0.629, single 0.447; split into 2: average and single 896 / 1, Ward 510 / 387.

**Conclusion:** Ward is used; the highest cophenetic correlation belongs to a useless split.

### k-means selection: silhouette, inertia, Calinski-Harabasz (`figures/clustering_choice.png`)
**Observation:** all three methods do best with 2 clusters; no sharp elbow in inertia.

**Statistical evidence:** k-means at k = 2: silhouette 0.441 (next 0.289), Calinski-Harabasz 971 (next 666), Davies-Bouldin 0.893 (next best 1.279); random data with no groups: silhouette at most 0.346. ARI at k = 2: k-means vs Ward 0.813, vs mixture 0.870, Ward vs mixture 0.758.

**Conclusion:** k = 2; real but not sharply separated.

### Bootstrap stability of the chosen k
**Observation:** the 2 clusters come back in every resample; 3 clusters is unstable.

**Statistical evidence:** mean ARI over 50 samples: k = 2 0.983 (worst 0.900), k = 3 0.674, k = 4 0.901, k = 7 0.761.

**Conclusion:** the 2-cluster solution is stable.

### Adjusted Rand index against `Class`
**Observation:** with 2 clusters, SAFAVI, IRAQI and most BERHI fall in the dark cluster; SOGAY, DOKOL, DEGLET and ROTANA fall in the light one.

**Statistical evidence:** share in the dark cluster: SAFAVI 99.5%, IRAQI 95.8%, BERHI 78.5%, SOGAY 13.8%, DOKOL 5.4%, DEGLET 5.1%, ROTANA 0.6%. ARI against cultivar: 0.262 at k = 2, 0.493 at k = 7, at most 0.502 (k = 6).

**Conclusion:** the clusters follow a broad dark / light division of the cultivars; they do not recover the seven cultivars.

### Cluster profiles in original units
**Observation:** the dark cluster is darker, with less colour variation, higher skewness and kurtosis; its fruit are also larger.

**Statistical evidence:** means (light vs dark): MeanRR 121.4 vs 66.5 (1.7 SD), SkewRG -0.14 vs 1.67 (1.7 SD), KurtosisRG 2.73 vs 8.89 (1.7 SD), MINOR_AXIS 467 vs 543 px (0.7 SD), MAJOR_AXIS 691 vs 845 px (not used for clustering). Sizes: light 550, dark 347.

**Conclusion:** one group is light, smaller fruit and the other dark, larger fruit; colour differs far more than width.

### Colour against size
**Observation:** the colour variables alone give almost the same clusters; width alone does not.

**Statistical evidence:** ARI with the 13-variable clusters: colour only 0.964, width only 0.050.

**Conclusion:** these are colour clusters. 12 of the 13 variables are colour, so this reflects the choice of variables as well as the fruit.

### Does the best number of groups depend on the variables?
**Observation:** using one colour channel instead of three still gives 2 groups. Giving width the same weight as all colour together gives 3: wide fruit (mostly Rotana, Iraqi and Berhi), narrow light fruit (mostly Dokol and Deglet) and very dark fruit (almost only Safavi). Sogay is split between the first two.

**Statistical evidence:** silhouette for 2 against 3 groups: all 13 variables 0.441 / 0.289; one channel 0.440 / 0.358 (RR), 0.448 / 0.372 (RG), 0.386 / 0.376 (RB, almost a tie); width weighted like colour 0.372 / 0.408; width and the mean of channel RR only 0.417 / 0.498. With equal weight, the 2-group split is no longer light against dark (ARI 0.213), and 5 groups match the cultivars better (ARI 0.786, against at most 0.502 with all 13 variables).

**Conclusion:** changed. The repeated colour channels do not create the light and dark groups, but the small weight of width (1 variable of 13) does matter. We therefore call them two main **colour** groups, and do not claim that 2 is the only natural number of groups.

### Subgroups within the two clusters (exploratory)
**Observation:** the dark cluster splits into two subgroups: one is mostly SAFAVI (darker, narrower fruit), the other mostly IRAQI and BERHI (less dark, wider). The light cluster does not split convincingly.

**Statistical evidence:** dark cluster at k = 2: silhouette 0.357 against at most 0.271 for data with no groups; stability 0.952; method agreement 0.66 to 0.85; subgroup of 211 contains 192 SAFAVI, subgroup of 136 contains 63 IRAQI and 48 BERHI; MeanRR 53.0 vs 87.5, MINOR_AXIS 493 vs 620 px. Light cluster: silhouette 0.230 against at most 0.223; method agreement 0.08 to 0.32.

**Conclusion:** there is evidence for two subtypes among the dark fruit, matching SAFAVI against IRAQI and BERHI, and no comparable evidence among the light fruit. This is an exploratory follow-up, suggested by the t-SNE and UMAP pictures, and the subgroups are less clear-cut than the main two.

## Why two main colour groups, and why two subtypes among the dark fruit

**Why two main colour groups.** The largest difference across the 13 variables is how light or dark the fruit are. Light fruit average 121 in brightness (MeanRR) and dark fruit 67, and their colour skewness and kurtosis differ just as much (about 1.7 standard deviations). Twelve of the 13 variables describe colour, so this difference dominates. Statistically, 2 groups give the best scores, three methods find nearly the same split, and it is stable under resampling. If width gets the same weight as colour, 3 groups score best, so this is a statement about colour.

**Why the dark fruit have two subtypes.** Dark fruit are not all alike. Safavi are very dark and narrow (brightness 53, width 493 px); Iraqi and Berhi are less dark and clearly wider (brightness 88, width 620 px). This gap is large enough to be detected: silhouette 0.357 against at most 0.271 for data with no subgroups.

**Why the light fruit do not.** Deglet, Dokol, Rotana and Sogay are much closer to each other in colour (average brightness 108 to 124), so no clear dividing line appears: silhouette 0.230 against at most 0.223 without subgroups, and the methods disagree. Their widths do differ (343 px for Dokol, 600 px for Rotana), but width is only 1 of the 13 variables.

**Why the subtypes are not counted as main groups.** Their separation (0.357) is weaker than that of light against dark (0.441), 3 groups on the whole dataset are unstable, and we looked for them only after seeing the t-SNE and UMAP pictures.

![Two main colour groups and the two dark subtypes](../../figures/clustering_groups.png)

## Why we say there are two main colour groups, even though the dark fruit have subtypes

| Check | Light against dark (main colour groups) | The two dark subtypes |
|---|---|---|
| How well separated (silhouette) | **0.441** | 0.357 |
| Random data with no groups reaches at most | 0.346 | 0.271 |
| Same groups again after resampling (1 = identical) | **0.983** | 0.952 |
| Agreement between the three methods | **0.76 to 0.87** | 0.66 to 0.85 |
| How it was found | from all fruit, planned in advance | inside the dark group only, after seeing the t-SNE and UMAP pictures |

1. Light against dark is the **largest** difference across the 13 variables; the subtypes are a smaller difference **inside** one of the two groups.
2. Asking for three groups on all fruit does not give "light + the two dark subtypes": it splits the light fruit instead, scores much lower (0.289) and is unstable (0.674).
3. So the subtypes are a second, weaker level: **two main colour groups, one of which has two subtypes.**
4. This holds for the 13 variables as they are. With width weighted like all colour together, 3 groups score best.

## Module conclusion
The 897 date fruit form two main colour groups, found without using the cultivar names: 550 light fruit (mostly Dokol, Rotana, Deglet and Sogay) and 347 dark fruit (mostly Safavi, Iraqi and Berhi). Two groups give the best scores (silhouette 0.441, above 0.346 for random data), agree across three methods and are stable under resampling (0.983 out of 1). The dark fruit have two subtypes: 211 very dark, narrow fruit (mostly Safavi) and 136 medium dark, wider fruit (mostly Iraqi and Berhi); the light fruit show no such split. The groups do not recover the seven cultivars (agreement 0.262), and the border between them is not sharp. They depend on colour making up 12 of the 13 variables: with width weighted like all colour together, three groups score best (silhouette 0.408 against 0.372 for two).

## Robustness (without outliers, with the abnormal fruit kept): unchanged or changed?
Unchanged. Without the 11 flagged fruit: ARI 1.000 with the main result, silhouette 0.444. With the abnormal fruit kept: ARI 0.991, silhouette 0.440.

## Limitations
- The best k (2) differs from the 7 cultivars; the labels are not the only structure.
- Results depend on the scaling and on the variable set: 12 of 13 variables are colour (colour alone reproduces the 2 clusters, ARI 0.96; width alone does not, 0.05). The best number of groups changes from 2 to 3 when width is weighted like all colour together.
- The preprocessing was compared using `Class`, so the pipeline is not fully unsupervised.
- A low agreement with `Class` does not mean the clusters are wrong.

## References
- Ward, J. H. (1963). Hierarchical grouping to optimize an objective function. JASA 58, 236-244.
- Rousseeuw, P. J. (1987). Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. Journal of Computational and Applied Mathematics 20, 53-65.
- Hubert, L., Arabie, P. (1985). Comparing partitions. Journal of Classification 2, 193-218.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, factor-analyzer, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.

# Module 06 conclusion: Clustering

Owner: see `docs/modules/module_06.md`. Status: not started. Suggested structure; keep what is useful.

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

## Results
One block per figure or table. Every number comes from your notebook.

### Linkage methods and cophenetic correlations
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### k-means selection: silhouette, inertia, Calinski-Harabasz (`figures/clustering_choice.png`)
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Bootstrap stability of the chosen k
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Adjusted Rand index against `Class`
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

### Cluster profiles in original units
**Observation:** 

**Statistical evidence:** 

**Conclusion:** 

## Module conclusion
(Summary: three to five sentences. Every number comes from the results above.)

## Limitations
- The best k (2) differs from the 7 cultivars; the labels are not the only structure.
- Results depend on the scaling and on the variable set: 12 of 13 variables are colour (colour alone reproduces the 2 clusters, ARI 0.96; width alone does not, 0.05).
- The preprocessing was compared using `Class`, so the pipeline is not fully unsupervised.
- A low agreement with `Class` does not mean the clusters are wrong.

## References
- Ward, J. H. (1963). Hierarchical grouping to optimize an objective function. JASA 58, 236-244.
- Rousseeuw, P. J. (1987). Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. Journal of Computational and Applied Mathematics 20, 53-65.
- Hubert, L., Arabie, P. (1985). Comparing partitions. Journal of Classification 2, 193-218.
- Software: Python with numpy, pandas, scipy, scikit-learn, statsmodels, factor-analyzer, matplotlib (versions in `uv.lock`).
- Check every reference before the final slide.

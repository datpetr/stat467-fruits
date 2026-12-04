# Module 06: Clustering (method 7)

| | |
|---|---|
| Owner | Petr |
| Start | Dec 7 |
| Deadline | Dec 13 |
| Course method | k-means, hierarchical clustering |

## Objective
Do natural player types exist without league labels?

## Input
`data/processed/clean_z.csv`.

## Tasks
- [ ] k-means for k = 2 to 8: inertia, silhouette, Calinski-Harabasz, ARI against the league groups (`preprocessing.league_group`) (`kmeans_selection`, `plot_elbow_silhouette`).
- [ ] Ward dendrogram and cophenetic correlation (`ward_clustering`, `plot_dendrogram`).
- [ ] Cluster profiles in original units (`cluster_profile`).
- [ ] Stability across random 80 percent subsamples (`cluster_stability`).

## Deliverables
- Tables in the notebook
- `figures/dendrogram.png`, `elbow_silhouette.png`
- `docs/conclusions/module_06_conclusion.md`

## Acceptance values (pilot run)
Silhouette about 0.20 at k = 2 and falling. ARI against the 7 league groups about 0.11 at k = 2 (0.20 against the former four groups). Ward cophenetic correlation about 0.41. k = 2 stability ARI about 0.97. Conclusion: weak cluster structure, players form a continuum.

Reproduce these within rounding with your own code and `config.SEED`. A mismatch means a mistake or a different choice: find out which, and write it down.

## Definition of done
- [ ] Functions implemented in `src/skillcraft/`, `ruff` and `pytest` pass.
- [ ] Notebook section runs top to bottom; every figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in.
- [ ] Reviewed by Petr (Dec 14-16) and explained to the group in 2 minutes.
- [ ] Pushed to `master`.

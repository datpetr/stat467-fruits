# Module 06: Clustering

| | |
|---|---|
| Suggested owner | Petr (can be swapped) |
| Suggested dates | Dec 11-15 |
| Notebook | `notebooks/module_06_clustering.ipynb` |
| Conclusion file | `docs/conclusions/module_06_conclusion.md` |

## Question
Do natural groups exist without the cultivar labels, and do they match the cultivars?

## Input
`clean_z.csv`, `clean_raw.csv` for profiles.

## Variables
P13; `Class` used only afterwards for ARI.

## Suggested steps
1. Hierarchical clustering (single, complete, average, Ward) and cophenetic correlations.
2. k-means for k = 2 to 10: silhouette, inertia, Calinski-Harabasz.
3. Bootstrap stability of the chosen k.
4. ARI of the clusters against Class; cluster profiles in original units.

## Output
`figures/clustering_choice.png`, profile table, conclusion file.

## Compare
k vs k; k-means vs Ward; clusters vs cultivars.

## Reference values (pilot run, Claude 2026-12-06)
silhouette k-means 0.441 at k = 2 (Ward 0.418); bootstrap ARI 0.984 (min 0.900); ARI vs cultivar 0.262 at k = 2, never above 0.503; cophenetic average 0.757, Ward 0.708, complete 0.629, single 0.447; clusters: dark large fruit n = 347 vs light small n = 550.

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_06.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Questions the examiner may ask
- Why is k = 2 chosen when there are 7 cultivars?
- What does low ARI mean?
- Why is cluster analysis not classification?

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without outliers (and without the zero-free check: see protocol section 4) and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

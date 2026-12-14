# Module 06: Clustering

| | |
|---|---|
| Suggested owner | Petr (can be swapped) |
| Suggested dates | Dec 13-15 |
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
4. ARI of the clusters against Class; cluster profiles in original units. State that 12 of 13 variables are colour, so these are colour clusters, and that preprocessing was compared using `Class`, so the pipeline is not fully unsupervised.

## Output
`figures/clustering_choice.png`, profile table, conclusion file.

## Compare
k vs k; k-means vs Ward; clusters vs cultivars.

## Result (2026-12-11)
**Two main colour groups: light fruit (550) and dark fruit (347). The dark fruit have two subtypes:** very dark, mostly Safavi (211) and medium dark, mostly Iraqi and Berhi (136).

We report two main colour groups, not three, because light against dark is better separated (silhouette 0.441 against 0.357), more stable (0.983 against 0.952), was found from all fruit, and asking for three groups on all fruit splits the light fruit instead and is unstable. Full reasoning: `docs/conclusions/module_06_conclusion.md`.

## Reference values (pilot run, Claude 2026-12-06)
silhouette k-means 0.441 at k = 2 (Ward 0.418); bootstrap ARI 0.984 (min 0.900); ARI vs cultivar 0.262 at k = 2, never above 0.503; cophenetic average 0.757, Ward 0.708, complete 0.629, single 0.447; clusters: dark large fruit n = 347 vs light small n = 550.

These are only a check. Reproduce them with your own code and `config.SEED`; if they differ, find out why and write it in `docs/decisions.md`.

## Slide card (write when the module is done, `presentation/slide_cards/module_06.md`)
Question, three numbers with their source, one figure, one conclusion, terms to define.

## Suggested definition of done
- [ ] Functions written in `src/datefruit/` and the notebook runs top to bottom.
- [ ] Each figure and table has Observation, Statistical evidence, Conclusion.
- [ ] Conclusion file filled in; slide card written; glossary terms added.
- [ ] Key result rerun without the fruit flagged as outliers, and with the abnormal fruit kept where it matters (protocol section 4), and noted.
- [ ] Reviewed by Petr and explained to the group in about 2 minutes.

## Summary at the end of the module
When the module is done, fill `docs/conclusions/module_06_conclusion.md`. It already has the definitions, one result block per planned figure or table, the likely limitations and the references. Your part is to write Observation, Statistical evidence and Conclusion for each block, and the **Module conclusion**: three to five sentences that summarise the module, with every number taken from your results. This summary also feeds the slide card.

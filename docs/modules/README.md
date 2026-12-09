# Modules, owners and timelines (suggested)

Effort points are rough (my estimate; edit freely). The aim of the split is roughly equal work, with Liza carrying the least analysis because she assembles the deck and presents the most slides.

| Module | Method (course list) | Suggested owner | Points |
|---|---|---|---|
| 01 Cleaning | data preparation | Petr | 8 |
| 02 EDA | 1 Exploratory data analysis | Sam | 8 |
| 03a Assumptions | support for 2 and 3 | Sam | 8 |
| 03b Mean vectors, MANOVA | 2 Inference about a mean vector, 3 Several multivariate means | Petr | 12 |
| 04a PCA, PCR | 4 | Liza | 10 |
| 04b Factor analysis | 5 | Sam | 10 |
| 05a LDA | 6 | Liza | 10 |
| 05b QDA | 6 | Sam | 6 |
| 06 Clustering | 7 | Petr | 10 |
| 07 CCA (bonus) | 8 | unassigned | (8) |
| Review, freeze, `conclusions.md` | - | Petr | 10 |
| `main_analysis.ipynb` | - | Sam | 8 |
| Deck, number trace, upload package | presentation | Liza | 18 |
| **Totals (without CCA)** | | Petr 40, Sam 40, Liza 38 | 118 |

## Timelines
Chosen plan (project head, 2026-12-09): **all analysis done and frozen by Dec 21, then 4 days (Dec 22 to 25) for the presentation only.** This assumes the Dec 25 deadline; the guideline PDF says Dec 18, so the deadline must still be confirmed (`docs/decisions.md` D02). If it really is Dec 18, this plan does not fit.

| Gate | Date |
|---|---|
| Deadline and dataset confirmed in writing | Dec 9-10 |
| Module 01 done and pushed | Dec 10 |
| Modules 02 to 07 delivered, each with its filled `docs/conclusions/module_XX_conclusion.md` | Dec 17 |
| Review, explain-backs, robustness reruns | Dec 18-20 |
| **Freeze** (no new analysis, numbers fixed), `main_analysis.ipynb` | Dec 21 |
| Deck built from the conclusion files, number trace | Dec 22-23 |
| Timed rehearsals (3, under 15 minutes) | Dec 23-24 |
| Upload by the corresponding member | Dec 25 (morning) |

Each module owner fills the module's conclusion file (same headings in every file) as soon as the notebook runs, so the deck on Dec 22 is assembled from them without re-analysis.

Dependencies: 03b uses the Box's M result of 03a; 05b calls `cv_classifier` from 05a (push it first); 04b uses the component count of 04a; CCA starts only after the other modules have results.

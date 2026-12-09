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
The upload date is Dec 25 (`docs/decisions.md` D02):

| Gate | Date |
|---|---|
| Date Fruit approved and the upload date confirmed in writing | Dec 12 |
| Module 01 done and pushed | Dec 12 |
| Modules 02 to 06 delivered | Dec 20 |
| Review and explain-backs | Dec 20-21 |
| Freeze, `conclusions.md`, `main_analysis.ipynb` | Dec 21 |
| Deck and number trace | Dec 23 |
| Upload by the corresponding member | Dec 24 (the deadline is Dec 25) |
| Timed rehearsals (3, under 15 minutes) | before the oral date |

The upload date is Dec 25 according to Petr (12 Dec). The guideline PDF says Dec 18 and orals Dec 21 to 25, so the group should confirm it in writing and check the oral date.

Dependencies: 03b uses the Box's M result of 03a; 05b calls `cv_classifier` from 05a (push it first); 04b uses the component count of 04a; CCA starts only after the other modules have results.

# Slide card: module 03b (draft until 03a adds Box's M)

- Module / owner / presenter: 03b Mean vectors and MANOVA / Petr / Petr
- Question (one sentence): Do the cultivars differ in their average size and colour, and by how much?
- Three numbers (value and source file or cell):
  - all 21 pairs of cultivars differ; closest Deglet and Sogay (D = 2.3), farthest Dokol and Iraqi (D = 11.3) (notebook module_03b, pairs table)
  - cultivar explains 89% of the variation in width and 77% in mean red, transformed scale (step 5)
  - Wald 31,096 against a chance cutoff of 124 (step 4)
- One figure (file): table from `figures/module_03b_anova.csv` (no chart yet)
- Conclusion (one sentence): the seven cultivars differ clearly in width and colour, width most of all.
- If asked "why not ordinary MANOVA only?": the spread differs between cultivars, so a second test keeps each cultivar's own spread and uses a bootstrap; both agree.
- Terms to define on the slide: MANOVA, eta squared, bootstrap

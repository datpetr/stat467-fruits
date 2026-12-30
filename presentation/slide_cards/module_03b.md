# Slide card: module 03b

- Module / owner / presenter: 03b Mean vectors and MANOVA / Petr / Petr
- Question (one sentence): Do the cultivars differ in their average size and colour, and by how much?
- Three numbers (value and source file or cell):
  - all 21 pairs of cultivars differ; closest Deglet and Sogay (D = 2.3), farthest Dokol and Iraqi (D = 11.3) (notebook module_03b, pairs table)
  - cultivar explains 89% of the variation in width and 77% in the mean of channel RR, transformed scale (step 5)
  - Wald 31,096 against a chance cutoff of 124 (step 4)
- Figures: slide 6 `figures/module_03b_mean_region.png`; slide 7 `figures/module_03b_dokol_safavi.png`; `figures/module_03b_eta2.png` for questions
- Conclusion (one sentence): the seven cultivars differ clearly in width and colour, width most of all.
- If asked "why not ordinary MANOVA only?": the spread differs between cultivars (Box's M, p < 0.001, also for Dokol and Safavi alone), so a second test keeps each cultivar's own spread and uses a bootstrap; both agree.
- If asked "what about normality?": it fails in every cultivar (Henze-Zirkler p < 0.001), but each cultivar has at least 65 fruit, so the means are close to normal (central limit theorem), and the bootstrap needs no normality. Checked directly: in Berhi, the smallest cultivar, skewness drops from 1.06 for single fruit to 0.09 for the means. Full table: notebook step 0.
- Terms to define on the slide: MANOVA, eta squared, bootstrap

> 2026-12-30 (D38): in the 13-slide deck this module is on slides 6 to 8; speakers and times are in `presentation/outline.md`.

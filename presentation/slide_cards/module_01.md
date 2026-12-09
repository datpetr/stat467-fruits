# Slide card: module 01

- Module / owner / presenter: 01 Data cleaning / Petr / (to assign)
- Question (one sentence): Is the data clean and is there one trusted file for every other module?
- Three numbers (value and source file or cell):
  - 898 x 35, 0 missing, 0 duplicates (notebook module_01, section 1)
  - 1 thin object removed: aspect ratio 535.5 vs at most 2.33 for the rest; 897 rows left (section 2)
  - max |skew| 4.457 to 0.303 after Yeo-Johnson; LDA accuracy 0.926 vs 0.912 without it (section 4)
- One figure (file): `figures/dist_before_after.png`
- Conclusion (one sentence): the data are complete, one segmentation artifact was removed, and a Yeo-Johnson transform removes the heavy tails; 11 multivariate outliers are kept and flagged.
- Terms to define on the slide: Yeo-Johnson transform, z-score, skewness, variance inflation factor, Mahalanobis distance

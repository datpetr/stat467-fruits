# Slide card: module 06

- Module / owner / presenter: 06 Clustering / Petr / Petr
- Question (one sentence): Do the fruit fall into natural groups without the cultivar names, and do the groups match the cultivars?
- Three numbers (value and source file or cell):
  - 2 main colour groups: 550 light and 347 dark fruit; separation score 0.441 vs at most 0.346 for random data (notebook module_06, sections 2 and 4)
  - dark fruit have 2 subtypes: 211 very dark (mostly Safavi), 136 medium dark (mostly Iraqi, Berhi) (section 5)
  - stable: 0.983 out of 1 over 50 resamples (section 3)
- One figure (file): `figures/clustering_groups.png`
- Conclusion (one sentence): by colour, the fruit split into light and dark; the dark ones further into Safavi against Iraqi and Berhi.
- Why two main colour groups: light against dark is the largest difference across the 13 variables, 12 of which describe colour (brightness 121 vs 67).
- Why subtypes: Safavi are much darker and narrower than Iraqi and Berhi, while the light cultivars look alike in colour (their widths differ).
- Why we still say two, not three: the subtypes are weaker (0.357 vs 0.441), exist only inside the dark group, and three groups on all fruit are unstable.
- If asked "isn't it three clusters?": "By colour it is two main groups, and one of them has two subtypes. Forcing three groups splits the light fruit instead and the result is unstable."
- If asked "does this depend on your variables?": "Yes. Colour is 12 of our 13 variables. If width gets the same weight as all colour, three groups score best (0.408 vs 0.372): wide fruit, narrow light fruit and very dark fruit. That is why we call them colour groups."
- Chart colours: blue = light fruit, orange = dark (very dark), green = medium dark.
- Terms to define on the slide: k-means, silhouette, bootstrap stability

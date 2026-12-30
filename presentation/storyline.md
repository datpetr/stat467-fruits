# Storyline (13 slides, 14:10 of 15:00)

Written by `scripts/build_deck.py`; edit the script, not this file. Based on `STAT467_Storyline_Revised.pdf`, matched to the current notebooks and chart rules.

**What can width tell us about a date?** Follow Dokol and Safavi from the first scatterplot to the final prediction.

## Where it differs from the PDF

- Colours are neutral unless a chart itself shows the difference (D34): no cultivar or method rainbow.
- Slide titles state the point of the chart.
- Slide 6 names Bonferroni as our interval, with T² beside it (D36).
- Slide 12 notes add the cultivar-name baseline (D31): the name alone predicts better (62.8 px) than 13 scores (64.7 px).
- Slide 4 reveals the scatterplot on one click; its notes mention that Iraqi is as weak as Safavi.

| # | Clock | Speaker | Slide | Evidence |
|---|---|---|---|---|
| 1 | 0:00–0:20 | Liza | How well does width predict length? | Sketch only, no data |
| 2 | 0:20–1:30 | Sam | From 898 images to 897 usable fruit | Module 01 notebook |
| 3 | 1:30–2:00 | Sam | Three questions for the same fruit | Analysis plan |
| 4 | 2:00–3:40 | Sam | Width tracks length closely in Dokol and weakly in Safavi | Module 02 notebook; main_analysis q1 |
| 5 | 3:40–5:00 | Sam | Groups differ in spread even after transformation | Module 03a notebook |
| 6 | 5:00–6:30 | Petr | How precisely do we know the Dokol averages? | Module 03b notebook, step 1 |
| 7 | 6:30–7:30 | Petr | Safavi is wider and has lower channel means | Module 03b notebook, step 3 |
| 8 | 7:30–9:00 | Petr | Cultivar accounts for 89% of the variation in width | Module 03b notebook, steps 4 and 5 |
| 9 | 9:00–10:15 | Liza | How many components should we keep? | Module 04a notebook, scree |
| 10 | 10:15–11:30 | Liza | The first two scores reflect colour; width stands out on PC3 | Module 04a notebook, loadings and width errors |
| 11 | 11:30–13:10 | Liza | Four scores help, but all 13 predict length best | Module 04a notebook, pcr-results |
| 12 | 13:10–14:00 | Petr | Safavi gained most; width alone still wins in three cultivars | Module 04a notebook, pcr-cultivars |
| 13 | 14:00–14:10 | Petr | Sources and credits | presentation/references.md |

## 1. How well does width predict length?

Liza, 0:00–0:20

Good morning. We are group 31. Look at two dates of the same width. Would you expect them to be equally long? And would knowing the variety change your answer? Sam first explains what we measured.

## 2. From 898 images to 897 usable fruit

Sam, 0:20–1:30

The Date Fruit dataset by Koklu and colleagues has 34 image measurements and a cultivar name for each of 898 fruit. A cultivar is a named variety. There are seven; we will keep coming back to Dokol and Safavi. Width and length are in pixels.

Nothing was missing or repeated. One Safavi object was 2.28 px wide, while the next narrowest was 228 px, so we removed it as an image error. We kept 11 unusual but plausible fruit.

Our 13 inputs are width and four summaries of each colour channel. Skewness and kurtosis describe asymmetry and tails. Length is what we predict, so formulas that use length are left out. Yeo-Johnson reduced the largest skewness from 4.46 to 0.30, and z-scores put the inputs on one scale.

If asked: pixel area is our discrete variable, cultivar the categorical one.

## 3. Three questions for the same fruit

Sam, 1:30–2:00

We ask three questions and answer them at the end. First let us look at how length varies.

## 4. Width tracks length closely in Dokol and weakly in Safavi

Sam, 2:00–3:40

The median length is about 546 px in Dokol and 884 px in Safavi. Some cultivars overlap, especially around 800 px. Would a wider date also be longer inside each cultivar?

[CLICK] The Pearson correlation measures how close two variables are to a straight line. Over all fruit it is 0.75. It rises to 0.81 in Dokol and falls to 0.11 in Safavi. One line for all fruit can miss the pattern inside a group.

Mean RG still correlates with length after accounting for width, partial r = -0.60, so colour might help. But mean RR and mean RG also overlap, r = 0.98. Can we simplify them?

If asked: Iraqi is just as weak, r = 0.08.

## 5. Groups differ in spread even after transformation

Sam, 3:40–5:00

The usual tests assume joint normality and equal covariance inside the cultivars. Lower skewness alone does not give joint normality: Henze-Zirkler rejects it in all seven. Box's M says the cultivars do not share one covariance matrix.

So we estimate each group separately. To see how large a test statistic could be under equal means, we shift the groups to a common mean and resample fruit inside each group 2,000 times. Petr first estimates the mean profile of one cultivar.

## 6. How precisely do we know the Dokol averages?

Petr, 5:00–6:30

A mean vector is the list of averages of several variables. Dokol is the largest group, 204 fruit. The mean width is about 343 px, and the interval reaches about 6 px either way, while single fruit have a standard deviation of about 31 px. The interval is about the average.

We report Bonferroni, which splits the 5 percent error over just these three means. Hotelling's T-squared protects every combination of the means, so it is a little wider. Both aim for 95 percent simultaneous coverage. With 204 fruit the central limit theorem helps, and a bootstrap agrees within 0.3 units.

## 7. Safavi is wider and has lower channel means

Petr, 6:30–7:30

Now two cultivars. Safavi is about 148 px wider on average and has much lower channel values. The joint test uses all 13 transformed inputs, with Hotelling's T-squared and a separate covariance for each cultivar. The statistic is 7,793, far above the bootstrap cutoff of 24. These two looked far apart from the start. Do the differences extend to all seven, including those whose lengths overlap?

## 8. Cultivar accounts for 89% of the variation in width

Petr, 7:30–9:00

MANOVA tests whether all seven mean vectors are equal. Pillai's trace is 2.96. Unequal covariances make the classical result approximate, and our separate-covariance bootstrap agrees: Wald 31,096 against a cutoff of 124. All 21 pairs differ after the Holm correction, which adjusts for many tests.

Eta squared is the share of variation between groups: 89 percent for transformed width. Some colour measures are large too, but they move together. How many different patterns are we really seeing?

## 9. How many components should we keep?

Liza, 9:00–10:15

Mean RR and mean RG correlate at 0.98. Principal component analysis combines the inputs into uncorrelated scores. An eigenvalue is the variance of one component. PC3 is above 1, so Kaiser keeps it. It is below what 2,000 simulated datasets of independent variables give, so parallel analysis keeps two. We choose four for description, because it is the first count that reaches our 90 percent target.

## 10. The first two scores reflect colour; width stands out on PC3

Liza, 10:15–11:30

A score is one fruit's value on a component. A loading is the correlation between a score and an input. Fruit with a high PC1 score have high average channel values. PC2 reflects how much colour varies inside a fruit, PC3 is mostly width, and PC4 adds a small contrast. These readings apply to the pooled data.

Three scores rebuild width with a mean error of 34.3 px, four with 18.7. Width was an input. Length was held back.

## 11. Four scores help, but all 13 predict length best

Liza, 11:30–13:10

Principal component regression is a linear model on the scores. We use five folds balanced by cultivar, so every fruit is predicted by a model that never saw it. Inside each training set, five more folds choose the number of scores, and the transformation and components are fitted again.

RMSE is in pixels and weights large errors more. Width alone gives 95.1, four scores 86.5, ordinary least squares on raw inputs 67.3, and 13 scores 64.7. All five training sets chose 13. With all 13, PCR only rotates the inputs, so it equals ordinary regression. A component with little variance can still help predict length. Petr shows which cultivars gained.

## 12. Safavi gained most; width alone still wins in three cultivars

Petr, 13:10–14:00

Safavi first: its width and length barely moved together. Width and colour cut its error from 150 to 75 px. For Deglet, Rotana and Sogay width alone did slightly better.

So, the answers. We know the Dokol mean width to about 6 px, and all cultivar pairs differ. Four scores describe the measurements well. For prediction we keep all 13. We tested new fruit of these cultivars; a new cultivar is unknown.

If asked about using the cultivar name: the name alone gives 62.8 px, with width 56.2, adding colour 55.3. Colour helps when the cultivar is unknown, mostly because it carries information about the cultivar.

If asked: after removing cultivar averages, four components keep 81.5 percent and width moves to PC4. We have no tree or batch numbers, so independence is an assumption.

## 13. Sources and credits

Petr, 14:00–14:10

These are our sources. Thank you; we are happy to take questions.

## If rehearsal goes over 14:10

Read only the width row on slide 6. On slide 8 give the MANOVA decision and one effect size. Keep the contrast between four and 13 scores and the return to Safavi.

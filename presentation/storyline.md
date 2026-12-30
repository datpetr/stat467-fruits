# Storyline (13 slides, 14:10 of 15:00)

Written by `scripts/build_deck.py`; edit the script, not this file. Based on `STAT467_Storyline_Revised.pdf`, matched to the current notebooks and chart rules.

**What can width tell us about a date?** Follow Dokol and Safavi from the first scatterplot to the final prediction.

## Where it differs from the PDF

- Colours are neutral unless a chart itself shows the difference (D34): no cultivar or method rainbow.
- Slide titles state the point of the chart.
- Slide 6 names Bonferroni as our interval, with T² beside it (D36).
- Slide 12 notes add the cultivar-name baseline (D31): the name alone predicts better (62.8 px) than 13 scores (64.7 px).
- Slide 4 keeps one chart on screen: the boxplot, then the scatterplot on one click.
- One chart or drawing per slide with short points beside it: charts replace the PDF tables.
- Slide 11 ends at 12:50, so slide 12 has 70 seconds for the cultivar-name comparison.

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
| 11 | 11:30–12:50 | Liza | Four scores help, but all 13 predict length best | Module 04a notebook, pcr-results |
| 12 | 12:50–14:00 | Petr | Safavi gained most; width alone still wins in three cultivars | Module 04a notebook, pcr-cultivars |
| 13 | 14:00–14:10 | Petr | Sources and credits | presentation/references.md |

## 1. How well does width predict length?

Liza, 0:00–0:20

Good morning, we are group 31. Two dates have the same width. Are they equally long? Would knowing the variety change your answer? Sam explains what we measured.

## 2. From 898 images to 897 usable fruit

Sam, 0:20–1:30

The Date Fruit dataset by Koklu and colleagues has 34 image measurements and a cultivar name, a named variety, for 898 fruit. There are seven cultivars; we will follow Dokol and Safavi.

Nothing was missing or repeated. One Safavi object was only 2.28 px wide, so we removed it as an image error.

Our 13 inputs are width and four summaries of each colour channel: mean, spread, skewness for asymmetry and kurtosis for tails. Length is what we predict, so formulas that use length are left out. A Yeo-Johnson transformation reduced the skewness, and z-scores put the inputs on one scale.

If asked: the next narrowest fruit was 228 px; we kept 11 unusual but plausible fruit; the largest skewness fell from 4.46 to 0.30; pixel area is our discrete variable, cultivar the categorical one.

## 3. Three questions for the same fruit

Sam, 1:30–2:00

We ask three questions and answer them at the end. First let us look at how length varies.

## 4. Width tracks length closely in Dokol and weakly in Safavi

Sam, 2:00–3:40

The chart shows the length of each cultivar. The dark line in a box is the median, and the box holds the middle half of the fruit. The median is about 546 px in Dokol and 884 px in Safavi,. Would a wider date also be longer inside each cultivar?

[CLICK] Now each dot is one fruit, with width across and length upwards. Blue is Dokol: the dots climb along a narrow band, so a wider Dokol date is usually longer. Orange is Safavi: the dots form a round cloud and its line is almost flat. The dashed line, fitted to all fruit, misses the Safavi cloud.

The Pearson correlation r measures how close two variables are to a straight line. Over all fruit it is 0.75, in Dokol 0.81 and in Safavi 0.11. Mean RG still goes with length after accounting for width, partial r = -0.60, so colour might help. But mean RR and mean RG overlap, r = 0.98.

If asked: Iraqi is just as weak as Safavi, r = 0.08.

## 5. Groups differ in spread even after transformation

Sam, 3:40–5:00

The usual tests assume two things inside each cultivar: joint normality and equal covariance. This chart checks the first. For every fruit we measure its distance from the centre of its cultivar, taking spreads and correlations into account. That is the Mahalanobis distance. If the data were normal, the dots would follow the dashed line. They rise above it, most of all in Safavi.

The Henze-Zirkler test rejects joint normality in all seven cultivars. Box's M says that the cultivars do not share one covariance matrix, so their spreads and correlations differ.

So each cultivar keeps its own covariance. And to see how large a test statistic could be if the means were equal, we shift the groups to a common mean and resample fruit inside each group 2,000 times. Petr first estimates the mean profile of one cultivar.

## 6. How precisely do we know the Dokol averages?

Petr, 5:00–6:30

A mean vector is the list of averages of several variables. Dokol is the largest group, 204 fruit, and we take width and the averages of channels RR and RG. A 95 percent confidence interval is a range of plausible values for the true average.

With three intervals at once, the chance that at least one misses grows. Bonferroni, the dark bars, splits the 5 percent error over the three. Hotelling's T-squared, the grey bars, protects every combination of the means, so it is a little wider. We have only three, so we report Bonferroni.

The mean width is about 343 px, and the interval reaches about 5 px either way, while single fruit have a standard deviation of about 31 px. So the average is known closely, but one fruit can be far from it.

If asked: with 204 fruit the central limit theorem helps, and a bootstrap agrees within 0.3 units.

## 7. Safavi is wider and has lower channel means

Petr, 6:30–7:30

Now two cultivars. Hotelling's T-squared measures how far apart two mean vectors are, compared with the spread inside the groups. Ours is 7,793, while chance alone rarely passes 24.

The chart shows which variables differ: one line per variable, for Dokol minus Safavi. The dashed line at zero means no difference, and no interval touches it. There are 13 intervals, many, so we use T-squared simultaneous ones. Dokol has higher channel means and spreads; Safavi is about 148 px wider, with higher skewness and kurtosis. These two looked far apart from the start. Do the differences extend to all seven?

## 8. Cultivar accounts for 89% of the variation in width

Petr, 7:30–9:00

MANOVA asks one question about all seven cultivars and all 13 variables together: are the mean vectors equal? We report Pillai's trace, 2.96, the statistic that suffers least from unequal covariances. It is still approximate, so we check it with our bootstrap: a Wald statistic of 31,096 against a cutoff of 124. At least one cultivar differs.

Which ones? We compare every pair, 21 in all, and every pair differs after the Holm correction, which adjusts for doing many tests. Deglet and Sogay are the closest.

How big are the differences? Eta squared is the share of a variable's variation that lies between cultivars: 0 means the cultivars look the same, 100 percent means all variation is between them. For transformed width it is 89 percent. Some colour measures are large too, but they move together. How many different patterns are we really seeing?

## 9. How many components should we keep?

Liza, 9:00–10:15

Mean RR and mean RG correlate at 0.98, so they tell us almost the same thing. Principal component analysis builds new scores that do not overlap. Each score is a weighted sum of one fruit's 13 standardized measurements. The first keeps the most variation.

An eigenvalue says how much variation one component holds. Each input starts with variance 1, so an eigenvalue above 1 holds more than a single measurement; that is the Kaiser rule, and it keeps three. Parallel analysis compares with 2,000 simulated datasets of unrelated variables: PC3 is not above them, so it keeps two. We choose four, because it is the first count that reaches our 90 percent target. So four is our choice.

## 10. The first two scores reflect colour; width stands out on PC3

Liza, 10:15–11:30

A loading is the correlation between a score and one measurement: close to plus or minus 1 means the score follows it closely. The chart shows two loadings that explain each score.

Take one fruit with a high first score: its average values in the colour channels are high. A high second score means its colour varies a lot across the fruit. The third score is mostly width, with some colour. The fourth is a small contrast between RR kurtosis and width. These readings describe all cultivars together.

What does the fourth score buy us? If we rebuild width from three scores, we miss by 34 px on average; with four, by 19. Width was an input. Length was held back, so predicting it is a fresh test.

## 11. Four scores help, but all 13 predict length best

Liza, 11:30–12:50

Principal component regression is a linear model on the scores. To test it fairly we use cross-validation: the fruit are split into five parts balanced by cultivar, the model learns on four parts and predicts the fifth, and each part takes its turn. So every fruit is predicted by a model that never saw it. The number of scores is chosen inside the training part only.

RMSE is the typical error in pixels, giving large errors more weight. Width alone gives 95.1, four scores 86.5, ordinary regression on raw inputs 67.3, and 13 scores 64.7. All five training sets chose 13, so a component with little variance can still help predict length. With all 13, PCR only rotates the inputs, so it equals ordinary regression.

## 12. Safavi gained most; width alone still wins in three cultivars

Petr, 12:50–14:00

Safavi first: its width and length barely moved together. Adding colour cut its error from 150 to 75 px. For Deglet, Rotana and Sogay width alone did slightly better.

One caution about colour. The cultivar name alone gives 62.8 px, better than our 64.7. With name and width it is 56.2, and colour adds only about 1 px. So colour helps when the cultivar is unknown, mostly because it carries information about the cultivar.

Our answers: cultivars differ in every pair; four scores describe the fruit well; prediction needs all 13. We tested new fruit of these cultivars, not new cultivars.

If asked: after removing cultivar averages, four components keep 81.5 percent and width moves to PC4. We have no batch numbers, so independence is an assumption.

## 13. Sources and credits

Petr, 14:00–14:10

These are our sources. Thank you; we are happy to take questions.

## If rehearsal goes over 14:10

Read only the width row on slide 6. On slide 8 give the MANOVA decision and one effect size. Keep the contrast between four and 13 scores and the return to Safavi.

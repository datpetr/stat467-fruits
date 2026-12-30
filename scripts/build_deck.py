"""Build the 13-slide deck and presentation/storyline.md from the saved results of the module notebooks.

Run from the repository root:  uv run --with python-pptx python scripts/build_deck.py
"""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Inches, Pt

from datefruit import analysis, config, plotting

DECK = config.ROOT / "presentation" / "Stat 467 Project Presentation Group 31.pptx"
STORY = config.ROOT / "presentation" / "storyline.md"
ICONS = config.ROOT / "presentation" / "icons"


def rgb(colour: str) -> RGBColor:
    return RGBColor.from_string(colour.lstrip("#").upper())


DARK, GREY, WHITE, PALE = RGBColor(43, 44, 52), rgb(plotting.INK), RGBColor(255, 255, 255), RGBColor(242, 242, 242)
ORANGE, BLUE = rgb(plotting.ORANGE), rgb(plotting.BLUE)


def saved(name: str) -> pd.DataFrame:
    return pd.read_csv(config.FIGURES / f"{name}.csv", index_col=0)


def text(slide, x, y, w, h, lines, size=16, colour=DARK, bold=False, align=PP_ALIGN.LEFT):
    """A text box; `lines` is a string or a list of (string, size, bold) paragraphs."""
    frame = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
    frame.word_wrap = True
    if isinstance(lines, str):
        lines = [(lines, size, bold)]
    for i, (line, line_size, line_bold) in enumerate(lines):
        p = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        p.alignment = align
        run = p.add_run()
        run.text = line
        run.font.size, run.font.bold, run.font.color.rgb = Pt(line_size), line_bold, colour


def points(slide, items, x=9.15):
    """Right-hand column: a marked circle with a bold line and a short explanation."""
    step = 1.3 if len(items) > 3 else 1.5
    for i, (mark, head, sub) in enumerate(items):
        y = 1.67 + i * step
        dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(0.66), Inches(0.66))
        dot.fill.solid()
        dot.fill.fore_color.rgb = DARK
        dot.line.fill.background()
        icon = ICONS / f"{mark}.png"
        if icon.exists():
            s_icon = slide.shapes.add_picture(str(icon), Inches(x + 0.17), Inches(y + 0.17), Inches(0.32), Inches(0.32))
            s_icon.name = f"Icon {mark}"
            text(slide, x + 0.85, y - 0.1, 13.2 - x - 0.85, 1.1, [(head, 18, True), (sub, 13, False)])
            continue
        dot.text_frame.margin_left = dot.text_frame.margin_right = 0
        p = dot.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = mark
        run.font.size, run.font.bold, run.font.color.rgb = Pt(14), True, WHITE
        text(slide, x + 0.85, y - 0.1, 13.2 - x - 0.85, 1.1, [(head, 18, True), (sub, 13, False)])


def picture(slide, fig, name):
    """Every chart has the same size and place: the left part of the slide."""
    fig.set_size_inches(8.2, 5.2)
    path = config.FIGURES / f"{name}.png"
    fig.savefig(path, dpi=220, facecolor="white")
    plt.close(fig)
    return slide.shapes.add_picture(str(path), Inches(0.5), Inches(1.45), Inches(8.2), Inches(5.2))


def untitled(fig):
    """The slide already has the title."""
    for ax in fig.axes:
        ax.set_title("", loc="left")
    return fig


def appear_on_click(slide, shape) -> None:
    """One click reveals `shape`. The PDF copy shows it already revealed."""
    slide._element.append(parse_xml(
        f'<p:timing {nsdecls("p")}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
        '<p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
        '<p:childTnLst><p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>'
        '<p:childTnLst><p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
        '<p:par><p:cTn id="5" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" nodeType="clickEffect">'
        '<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="6" dur="1" fill="hold">'
        f'<p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{shape.shape_id}"/></p:tgtEl>'
        '<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
        '<p:to><p:strVal val="visible"/></p:to></p:set></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
        '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0">'
        '<p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0">'
        '<p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
        "</p:timing>"))


# ---------------------------------------------------------------- results
raw = pd.read_csv(config.CLEAN_RAW)
dokol_ci = saved("module_03b_dokol_ci")
eta2 = saved("module_03b_anova")["eta2"]
variance = saved("module_04a_variance")
loadings = saved("module_04a_loadings")
pcr = saved("module_04a_pcr")
predictions = analysis.pcr_predictions(raw, raw[config.PCR_TARGET])
by_cultivar = analysis.pcr_by_cultivar(predictions, raw[config.GROUP])
references = [line[2:].replace("*", "") for line in
              (config.ROOT / "presentation" / "references.md").read_text().splitlines() if line.startswith("- ")]
typical = raw.groupby(config.GROUP)[[config.PCR_TARGET, "MINOR_AXIS", "MeanRR"]].median()
typical = typical.sort_values(config.PCR_TARGET)
distances = {("Transformed", name): analysis.mahalanobis_distances(fruit[config.PREDICTORS].to_numpy())
             for name, fruit in pd.read_csv(config.CLEAN_Z).groupby(config.GROUP)}


def date(slide, x, y, w, h, colour):
    oval = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(w), Inches(h))
    oval.fill.solid()
    oval.fill.fore_color.rgb = colour
    oval.line.fill.background()


def shade(value) -> RGBColor:
    """Between the dark and the light date colour, by median channel RR."""
    low, high = typical["MeanRR"].min(), typical["MeanRR"].max()
    t = (value - low) / (high - low)
    dark, light = rgb(plotting.DATE_DARK), rgb(plotting.DATE_LIGHT)
    return RGBColor(*[round(d + t * (v - d)) for d, v in zip(dark, light)])


# ---------------------------------------------------------------- slides
def title_slide(s):
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = DARK
    text(s, 0.8, 0.8, 7.0, 2.6, "How well does width predict length?", 40, WHITE, True)
    text(s, 0.8, 4.6, 7.0, 1.8, [("Samuil Datsenko · Petr Datsenko · Elizaveta Polyakova", 18, False),
                                 ("STAT 467 Multivariate Data Analysis · Group 31", 18, False)], colour=WHITE)
    for y, length, caption in ((1.7, 3.2, "Same width"), (4.2, 4.6, "Different lengths")):
        x = 10.5 - length / 2
        oval = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(length), Inches(1.4))
        oval.fill.solid()
        oval.fill.fore_color.rgb = PALE
        oval.line.fill.background()
        for start, end, colour in (((x, y + 0.7), (x + length, y + 0.7), BLUE), ((10.5, y), (10.5, y + 1.4), ORANGE)):
            line = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, *[Inches(v) for v in (*start, *end)])
            line.line.color.rgb, line.line.width = colour, Pt(4)
        text(s, 8.5, y - 0.5 if y < 3 else y + 1.5, 4.0, 0.4, caption, 16, WHITE, True, PP_ALIGN.CENTER)
    text(s, 8.3, 6.6, 4.4, 0.4, "orange = width · blue = length", 13, WHITE, align=PP_ALIGN.CENTER)


def data_slide(s):
    scale, x = 0.0018, 0.6
    counts = raw[config.GROUP].value_counts()
    for name, r in typical.iterrows():
        w, h = r["MINOR_AXIS"] * scale, r[config.PCR_TARGET] * scale
        date(s, x, 4.7 - h, w, h, shade(r["MeanRR"]))
        text(s, x + w / 2 - 0.6, 4.8, 1.2, 0.7, [(name.title(), 13, True), (f"{counts[name]} fruit", 13, False)],
             align=PP_ALIGN.CENTER)
        x += w + 0.22
    text(s, 0.6, 5.8, 8.2, 0.4, "Typical fruit to scale · darker = lower channel RR", 13, GREY, align=PP_ALIGN.CENTER)
    points(s, [("ruler", "13 inputs", "width and 12 colour summaries"), ("bullseye", "Target: length", "in pixels"),
               ("broom", "897 of 898 kept", "one image error removed"), ("check", "Skew 4.46 → 0.30", "Yeo–Johnson")])


def questions_slide(s):
    w, h = typical.loc["SAFAVI", "MINOR_AXIS"] * 0.0052, typical.loc["SAFAVI", config.PCR_TARGET] * 0.0052
    x, y = 4.0 - w / 2, 3.9 - h / 2
    date(s, x, y, w, h, shade(typical.loc["SAFAVI", "MeanRR"]))
    for start, end in (((x + w + 0.35, y), (x + w + 0.35, y + h)), ((x, y + h + 0.25), (x + w, y + h + 0.25))):
        line = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, *[Inches(v) for v in (*start, *end)])
        line.line.color.rgb, line.line.width = DARK, Pt(3)
    text(s, x + w + 0.5, 3.7, 1.8, 0.4, "length", 18)
    text(s, x, y + h + 0.35, w, 0.4, "width", 18, align=PP_ALIGN.CENTER)
    points(s, [("scale", "1. How do cultivars differ?", "mean vectors, MANOVA"),
               ("layers", "2. How few scores?", "principal components"),
               ("bullseye", "3. Better than width?", "component regression")])


def eda_slide(s):
    picture(s, plotting.slide_length_figure(raw), "slide_04_length")
    scatter = picture(s, plotting.slide_width_length_figure(raw), "slide_04_width_length")
    appear_on_click(s, scatter)
    points(s, [("check", "Dokol r = 0.81", "wider means longer"), ("xmark", "Safavi r = 0.11", "almost no link"),
               ("ruler", "All fruit r = 0.75", "one line hides groups"), ("question", "r", "straight-line link, −1 to 1")])


def assumptions_slide(s):
    picture(s, untitled(plotting.joint_normality_slide_figure(distances)), "slide_05_normality")
    points(s, [("xmark", "Not normal", "7 of 7 cultivars"), ("xmark", "Spreads differ", "Box's M, p < 0.001"),
               ("shield", "Own covariance", "for each cultivar"), ("check", "Bootstrap", "2,000 resamples")])


def dokol_slide(s):
    picture(s, plotting.slide_interval_figure(dokol_ci), "slide_06_intervals")
    points(s, [("B", "Bonferroni", "few intervals: our choice"), ("T²", "Simultaneous", "all at once, wider"),
               ("ruler", "204 Dokol fruit", "95% confidence"), ("check", "Bootstrap agrees", "within 0.3 units")])


def pair_slide(s):
    fig = plotting.mean_difference_figure(saved("module_03b_dokol_safavi"), "")
    fig.axes[0].set_xlabel("Dokol minus Safavi, in standard deviations (0 = no difference)")
    picture(s, fig, "slide_07_difference")
    points(s, [("check", "13 of 13 differ", "T² simultaneous intervals"), ("T²", "7,793", "chance rarely passes 24"),
               ("ruler", "Safavi 148 px wider", "491 against 343")])


def seven_slide(s):
    picture(s, plotting.slide_eta2_figure(eta2), "slide_08_eta2")
    points(s, [("scale", "Means differ", "MANOVA: Pillai 2.96, p < 0.001"), ("check", "All 21 pairs", "after Holm correction"),
               ("layers", "All 13 inputs", "Welch ANOVA, Holm"), ("question", "Closest pair", "Deglet and Sogay")])


def count_slide(s):
    picture(s, plotting.slide_scree_figure(variance["eigenvalue"]), "slide_09_scree")
    points(s, [("2", "Parallel analysis", "PC3 1.087 is below random 1.143"),
               ("3", "Kaiser rule", "three eigenvalues above 1"),
               ("4", "90% target: ours", "86.8% with three, 90.8% with four")])


def loadings_slide(s):
    picture(s, plotting.slide_loadings_figure(loadings), "slide_10_loadings")
    points(s, [("1", "Colour level", "PC1"), ("2", "Colour spread", "PC2"), ("3", "Width and colour", "PC3"),
               ("4", "Tail shape and width", "PC4: width error 34 → 19 px")])


def prediction_slide(s):
    picture(s, untitled(plotting.pcr_comparison_figure(pcr, len(config.PREDICTORS))), "slide_11_pcr")
    points(s, [("layers", "Four scores: 86.5 px", "width alone 95.1"), ("check", "All 13: 64.7 px", "chosen every time"),
               ("scale", "Same as OLS", "the inputs, rotated")])


def answer_slide(s):
    picture(s, plotting.slide_cultivar_error_figure(by_cultivar), "slide_12_cultivar_error")
    points(s, [("1", "Cultivars differ", "all 21 pairs; Dokol width 343 ± 5 px"),
               ("2", "Four scores describe", "90.8% of the variation"),
               ("3", "Prediction needs all 13", "better than width in 4 of 7")])
    text(s, 9.15, 6.2, 3.9, 0.6, "Tested on new fruit of these cultivars only.", 13, GREY)


def sources_slide(s):
    text(s, 0.6, 1.35, 12.1, 5.6, [(r, 12, False) for r in references] + [
        ("Methods: STAT 467 course material.", 12, False),
        ("Software: Python with NumPy, pandas, SciPy, scikit-learn, statsmodels and Matplotlib.", 12, False)])


# clock, speaker, step (question number), title, builder, evidence, speaker notes
SLIDES = [
    ("0:00–0:20", "Liza", 0, "How well does width predict length?", title_slide, "Sketch only, no data",
     "Good morning, we are group 31. Two dates have the same width. Are they equally long? Would knowing the variety "
     "change your answer? Sam explains what we measured."),
    ("0:20–1:30", "Sam", 0, "From 898 images to 897 usable fruit", data_slide, "Module 01 notebook",
     "The Date Fruit dataset by Koklu and colleagues has 34 image measurements and a cultivar name, a named variety, "
     "for 898 fruit. There are seven cultivars; we will follow Dokol and Safavi.\n\nNothing was missing or repeated. "
     "One Safavi object was only 2.28 px wide, so we removed it as an image error.\n\nOur 13 inputs are width and "
     "four summaries of each colour channel: mean, spread, skewness for asymmetry and kurtosis for tails. Length is "
     "what we predict, so formulas that use length are left out. A Yeo-Johnson transformation reduced the skewness, "
     "and z-scores put the inputs on one scale.\n\nIf asked: the next narrowest fruit was 228 px; we kept 11 unusual "
     "but plausible fruit; the largest skewness fell from 4.46 to 0.30; pixel area is our discrete variable, cultivar "
     "the categorical one."),
    ("1:30–2:00", "Sam", 0, "Three questions for the same fruit", questions_slide, "Analysis plan",
     "We ask three questions and answer them at the end. First let us look at how length varies."),
    ("2:00–3:40", "Sam", 1, "Width tracks length closely in Dokol and weakly in Safavi", eda_slide,
     "Module 02 notebook; main_analysis q1",
     'The chart shows the length of each cultivar. The dark line in a box is the median, and the box holds the middle half of the fruit. The median is about 546 px in Dokol and 884 px in Safavi,. Would a wider date also be longer inside each cultivar?\n\n[CLICK] Now each dot is one fruit, with width across and length upwards. Blue is Dokol: the dots climb along a narrow band, so a wider Dokol date is usually longer. Orange is Safavi: the dots form a round cloud and its line is almost flat. The dashed line, fitted to all fruit, misses the Safavi cloud.\n\nThe Pearson correlation r measures how close two variables are to a straight line. Over all fruit it is 0.75, in Dokol 0.81 and in Safavi 0.11. Mean RG still goes with length after accounting for width, partial r = -0.60, so colour might help. But mean RR and mean RG overlap, r = 0.98.\n\nIf asked: Iraqi is just as weak as Safavi, r = 0.08.'),
    ("3:40–5:00", "Sam", 1, "Groups differ in spread even after transformation", assumptions_slide,
     "Module 03a notebook",
     "The usual tests assume two things inside each cultivar: joint normality and equal covariance. This chart checks the first. For every fruit we measure its distance from the centre of its cultivar, taking spreads and correlations into account. That is the Mahalanobis distance. If the data were normal, the dots would follow the dashed line. They rise above it, most of all in Safavi.\n\nThe Henze-Zirkler test rejects joint normality in all seven cultivars. Box's M says that the cultivars do not share one covariance matrix, so their spreads and correlations differ.\n\nSo each cultivar keeps its own covariance. And to see how large a test statistic could be if the means were equal, we shift the groups to a common mean and resample fruit inside each group 2,000 times. Petr first estimates the mean profile of one cultivar."),
    ("5:00–6:30", "Petr", 1, "How precisely do we know the Dokol averages?", dokol_slide,
     "Module 03b notebook, step 1",
     "A mean vector is the list of averages of several variables. Dokol is the largest group, 204 fruit, and we take width and the averages of channels RR and RG. A 95 percent confidence interval is a range of plausible values for the true average.\n\nWith three intervals at once, the chance that at least one misses grows. Bonferroni, the dark bars, splits the 5 percent error over the three. Hotelling's T-squared, the grey bars, protects every combination of the means, so it is a little wider. We have only three, so we report Bonferroni.\n\nThe mean width is about 343 px, and the interval reaches about 5 px either way, while single fruit have a standard deviation of about 31 px. So the average is known closely, but one fruit can be far from it.\n\nIf asked: with 204 fruit the central limit theorem helps, and a bootstrap agrees within 0.3 units."),
    ("6:30–7:30", "Petr", 1, "Safavi is wider and has lower channel means", pair_slide,
     "Module 03b notebook, step 3",
     "Now two cultivars. Hotelling's T-squared measures how far apart two mean vectors are, compared with the spread inside the groups. Ours is 7,793, while chance alone rarely passes 24.\n\nThe chart shows which variables differ: one line per variable, for Dokol minus Safavi. The dashed line at zero means no difference, and no interval touches it. There are 13 intervals, many, so we use T-squared simultaneous ones. Dokol has higher channel means and spreads; Safavi is about 148 px wider, with higher skewness and kurtosis. These two looked far apart from the start. Do the differences extend to all seven?"),
    ("7:30–9:00", "Petr", 1, "Cultivar accounts for 89% of the variation in width", seven_slide,
     "Module 03b notebook, steps 4 and 5",
     "MANOVA asks one question about all seven cultivars and all 13 variables together: are the mean vectors equal? We report Pillai's trace, 2.96, the statistic that suffers least from unequal covariances. It is still approximate, so we check it with our bootstrap: a Wald statistic of 31,096 against a cutoff of 124. At least one cultivar differs.\n\nWhich ones? We compare every pair, 21 in all, and every pair differs after the Holm correction, which adjusts for doing many tests. Deglet and Sogay are the closest.\n\nHow big are the differences? Eta squared is the share of a variable's variation that lies between cultivars: 0 means the cultivars look the same, 100 percent means all variation is between them. For transformed width it is 89 percent. Some colour measures are large too, but they move together. How many different patterns are we really seeing?"),
    ("9:00–10:15", "Liza", 2, "How many components should we keep?", count_slide, "Module 04a notebook, scree",
     "Mean RR and mean RG correlate at 0.98, so they tell us almost the same thing. Principal component analysis builds new scores that do not overlap. Each score is a weighted sum of one fruit's 13 standardized measurements. The first keeps the most variation.\n\nAn eigenvalue says how much variation one component holds. Each input starts with variance 1, so an eigenvalue above 1 holds more than a single measurement; that is the Kaiser rule, and it keeps three. Parallel analysis compares with 2,000 simulated datasets of unrelated variables: PC3 is not above them, so it keeps two. We choose four, because it is the first count that reaches our 90 percent target. So four is our choice."),
    ("10:15–11:30", "Liza", 2, "The first two scores reflect colour; width stands out on PC3", loadings_slide,
     "Module 04a notebook, loadings and width errors",
     'A loading is the correlation between a score and one measurement: close to plus or minus 1 means the score follows it closely. The chart shows two loadings that explain each score.\n\nTake one fruit with a high first score: its average values in the colour channels are high. A high second score means its colour varies a lot across the fruit. The third score is mostly width, with some colour. The fourth is a small contrast between RR kurtosis and width. These readings describe all cultivars together.\n\nWhat does the fourth score buy us? If we rebuild width from three scores, we miss by 34 px on average; with four, by 19. Width was an input. Length was held back, so predicting it is a fresh test.'),
    ("11:30–12:50", "Liza", 3, "Four scores help, but all 13 predict length best", prediction_slide,
     "Module 04a notebook, pcr-results",
     'Principal component regression is a linear model on the scores. To test it fairly we use cross-validation: the fruit are split into five parts balanced by cultivar, the model learns on four parts and predicts the fifth, and each part takes its turn. So every fruit is predicted by a model that never saw it. The number of scores is chosen inside the training part only.\n\nRMSE is the typical error in pixels, giving large errors more weight. Width alone gives 95.1, four scores 86.5, ordinary regression on raw inputs 67.3, and 13 scores 64.7. All five training sets chose 13, so a component with little variance can still help predict length. With all 13, PCR only rotates the inputs, so it equals ordinary regression.'),
    ("12:50–14:00", "Petr", 3, "Safavi gained most; width alone still wins in three cultivars", answer_slide,
     "Module 04a notebook, pcr-cultivars",
     'Safavi first: its width and length barely moved together. Adding colour cut its error from 150 to 75 px. For Deglet, Rotana and Sogay width alone did slightly better.\n\nOne caution about colour. The cultivar name alone gives 62.8 px, better than our 64.7. With name and width it is 56.2, and colour adds only about 1 px. So colour helps when the cultivar is unknown, mostly because it carries information about the cultivar.\n\nOur answers: cultivars differ in every pair; four scores describe the fruit well; prediction needs all 13. We tested new fruit of these cultivars, not new cultivars.\n\nIf asked: after removing cultivar averages, four components keep 81.5 percent and width moves to PC4. We have no batch numbers, so independence is an assumption.'),
    ("14:00–14:10", "Petr", 0, "Sources and credits", sources_slide, "presentation/references.md",
     "These are our sources. Thank you; we are happy to take questions."),
]


def main() -> None:
    deck = Presentation(DECK)  # keeps the theme and layouts; every slide is rebuilt
    ids = deck.slides._sldIdLst
    for item in list(ids):
        deck.part.drop_rel(item.rId)
        ids.remove(item)
    blank = next(layout for layout in deck.slide_layouts if layout.name == "Blank") \
        if any(layout.name == "Blank" for layout in deck.slide_layouts) else deck.slide_layouts[-1]
    for number, (clock, speaker, step, title, build, _, notes) in enumerate(SLIDES, 1):
        s = deck.slides.add_slide(blank)
        for placeholder in list(s.placeholders):
            placeholder._element.getparent().remove(placeholder._element)
        if number > 1:
            text(s, 0.6, 0.35, 10.6, 0.9, title, 28 if len(title) < 52 else 24, bold=True)
            text(s, 12.3, 6.95, 0.8, 0.35, str(number), 11, GREY, align=PP_ALIGN.RIGHT)
        for k in (1, 2, 3) if step else ():
            dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(11.4 + 0.45 * k), Inches(0.58), Inches(0.36), Inches(0.36))
            dot.fill.solid()
            dot.fill.fore_color.rgb = DARK if k == step else PALE
            dot.line.fill.background()
            dot.text_frame.margin_left = dot.text_frame.margin_right = 0
            p = dot.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            run = p.add_run()
            run.text = str(k)
            run.font.size, run.font.bold, run.font.color.rgb = Pt(12), True, WHITE if k == step else GREY
        build(s)
        s.notes_slide.notes_text_frame.text = f"Presenter: {speaker}. {clock}.\n\n{notes}"
    deck.save(DECK)
    STORY.write_text(story())
    print(f"{len(SLIDES)} slides written")


def story() -> str:
    lines = [
        "# Storyline (13 slides, 14:10 of 15:00)", "",
        "Written by `scripts/build_deck.py`; edit the script, not this file. Based on "
        "`STAT467_Storyline_Revised.pdf`, matched to the current notebooks and chart rules.", "",
        "**What can width tell us about a date?** Follow Dokol and Safavi from the first scatterplot to the final "
        "prediction.", "",
        "## Where it differs from the PDF", "",
        "- Colours are neutral unless a chart itself shows the difference (D34): no cultivar or method rainbow.",
        "- Slide titles state the point of the chart.",
        "- Slide 6 names Bonferroni as our interval, with T² beside it (D36).",
        "- Slide 12 notes add the cultivar-name baseline (D31): the name alone predicts better (62.8 px) than 13 "
        "scores (64.7 px).",
        "- Slide 4 keeps one chart on screen: the boxplot, then the scatterplot on one click.",
        "- One chart or drawing per slide with short points beside it: charts replace the PDF tables.",
        "- Slide 11 ends at 12:50, so slide 12 has 70 seconds for the cultivar-name comparison.", "",
        "| # | Clock | Speaker | Slide | Evidence |", "|---|---|---|---|---|",
    ]
    lines += [f"| {n} | {clock} | {who} | {title} | {source} |"
              for n, (clock, who, _, title, _, source, _) in enumerate(SLIDES, 1)]
    for n, (clock, who, _, title, _, _, notes) in enumerate(SLIDES, 1):
        lines += ["", f"## {n}. {title}", "", f"{who}, {clock}", "", notes]
    lines += ["", "## If rehearsal goes over 14:10", "",
              "Read only the width row on slide 6. On slide 8 give the MANOVA decision and one effect size. Keep the "
              "contrast between four and 13 scores and the return to Safavi.", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    main()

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
        dot.text_frame.margin_left = dot.text_frame.margin_right = 0
        p = dot.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = mark
        run.font.size, run.font.bold, run.font.color.rgb = Pt(14), True, WHITE
        text(slide, x + 0.85, y - 0.1, 13.2 - x - 0.85, 1.1, [(head, 18, True), (sub, 13, False)])


def table(slide, x, y, widths, rows, size=15, row_height=0.55, header=True):
    shape = slide.shapes.add_table(len(rows), len(widths), Inches(x), Inches(y), Inches(sum(widths)),
                                   Inches(row_height * len(rows)))
    grid = shape.table
    for column, width in zip(grid.columns, widths):
        column.width = Inches(width)
    for r, row in enumerate(rows):
        for c, value in enumerate(row):
            cell = grid.cell(r, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = PALE if header and r == 0 else WHITE
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if c == 0 or not header else PP_ALIGN.CENTER
            run = p.add_run()
            run.text = value
            run.font.size, run.font.bold, run.font.color.rgb = Pt(size), (header and r == 0) or c == 0, DARK


def picture(slide, fig, name, x, y, w):
    plotting.save_figure(fig, name)
    plt.close(fig)
    return slide.shapes.add_picture(str(config.FIGURES / f"{name}.png"), Inches(x), Inches(y), width=Inches(w))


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
names = ["MINOR_AXIS", "MeanRR", "MeanRG"]
labels = ["Width (pixels)", "Mean of channel RR", "Mean of channel RG"]
means = raw.groupby(config.GROUP)[names].mean()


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
    table(s, 0.6, 1.7, [2.2, 5.9], [
        ["In one row", "34 image measurements and one cultivar name"],
        ["13 inputs", "Width + mean, SD, skewness, kurtosis of RR, RG, RB"],
        ["Target", "Length (pixels), kept out of the inputs"],
        ["Cleaning", "1 Safavi object 2.28 px wide removed; 11 unusual fruit kept"],
        ["Preparation", "Yeo–Johnson (largest skew 4.46 → 0.30), then z-scores"],
    ], 15, 0.8, header=False)
    points(s, [("7", "Cultivars", "named varieties"), ("898", "Fruit photographed", "no missing values or duplicates"),
               ("897", "Fruit analysed", "one image error removed")])


def questions_slide(s):
    for i, (question, sub) in enumerate((
            ("How precisely can we describe a typical cultivar, and how do cultivars differ?", "mean vectors, MANOVA"),
            ("How few scores can summarize width and colour while keeping useful detail?", "principal components"),
            ("Do those same scores predict length better than width alone?", "principal component regression"))):
        y = 1.9 + i * 1.6
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.8), Inches(y), Inches(0.8), Inches(0.8))
        dot.fill.solid()
        dot.fill.fore_color.rgb = DARK
        dot.line.fill.background()
        dot.text_frame.text = str(i + 1)
        dot.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        text(s, 1.9, y - 0.05, 10.8, 1.2, [(question, 22, True), (sub, 15, False)])


def eda_slide(s):
    picture(s, plotting.slide_length_figure(raw), "slide_04_length", 0.4, 1.45, 6.2)
    right = picture(s, plotting.slide_width_length_figure(raw), "slide_04_width_length", 6.75, 1.45, 6.2)
    appear_on_click(s, right)


def assumptions_slide(s):
    table(s, 0.6, 1.9, [2.6, 3.0, 2.7], [
        ["Check", "Evidence", "So we"],
        ["Joint normality", "Henze–Zirkler rejects in 7 of 7", "check by resampling"],
        ["Equal covariance", "Box's M, p < 0.001", "estimate each group separately"],
        ["Equal spread", "Levene rejects for 12 of 13", "do not pool variances"],
    ], 15, 0.9)
    points(s, [("✕", "Not normal", "within each cultivar"), ("✕", "Spreads differ", "between cultivars"),
               ("↻", "Bootstrap", "resample our own fruit 2,000 times")])


def dokol_slide(s):
    rows = [["Measurement", "Mean", "Bonferroni (ours)", "Hotelling T²", "Bootstrap"]]
    for name, label in zip(names, labels):
        r = dokol_ci.loc[name]
        rows.append([label, f"{r['mean']:.2f}"] + [f"{r[k + '_low']:.1f} – {r[k + '_high']:.1f}"
                                                  for k in ("bonf", "t2", "boot")])
    table(s, 0.6, 2.0, [3.3, 1.5, 2.6, 2.4, 2.3], rows, 17, 0.75)
    text(s, 0.6, 5.5, 12.0, 0.9, [("204 Dokol fruit · 95% simultaneous confidence intervals", 16, True),
                                  ("The interval is for the average fruit, not for one fruit.", 16, False)])


def pair_slide(s):
    rows = [["Mean", "Dokol (204 fruit)", "Safavi (198 fruit)"]]
    rows += [[label, f"{means.loc['DOKOL', n]:.2f}", f"{means.loc['SAFAVI', n]:.2f}"] for n, label in zip(names, labels)]
    table(s, 0.6, 2.1, [3.6, 2.3, 2.3], rows, 17, 0.75)
    text(s, 0.6, 5.4, 8.2, 0.5, "Three of the 13 measurements, in original units. The test uses all 13.", 14, GREY)
    points(s, [("T²", "7,793", "distance between the two mean vectors"),
               ("95%", "Chance rarely passes 24", "bootstrap cutoff, p < 0.001"),
               ("≠", "Different profiles", "separate covariance for each cultivar")])


def seven_slide(s):
    picture(s, plotting.slide_eta2_figure(eta2), "slide_08_eta2", 0.5, 1.7, 8.3)
    points(s, [("7", "Means are not all equal", "MANOVA: Pillai 2.96, p < 0.001"),
               ("21", "All 21 pairs differ", "after Holm correction"),
               ("13", "All 13 inputs differ", "Welch ANOVA, Holm"),
               ("≈", "Closest pair", "Deglet and Sogay")])


def count_slide(s):
    picture(s, plotting.slide_scree_figure(variance["eigenvalue"]), "slide_09_scree", 0.4, 1.6, 8.4)
    points(s, [("2", "Parallel analysis", "PC3 1.087 is below random 1.143"),
               ("3", "Kaiser rule", "three eigenvalues above 1"),
               ("4", "90% target: our choice", "86.8% with three, 90.8% with four")])


def loadings_slide(s):
    rows = [["Score", "Reading", "Strongest loading", "Another loading"]]
    for pc, reading, pair in (("PC1", "Colour level", ("MeanRR", "MeanRG")),
                              ("PC2", "Colour spread", ("StdDevRG", "StdDevRB")),
                              ("PC3", "Width and colour", ("MINOR_AXIS", "KurtosisRB")),
                              ("PC4", "Tail shape and width", ("KurtosisRR", "MINOR_AXIS"))):
        rows.append([pc, reading] + [f"{plotting.PREDICTOR_LABELS[n]}  {loadings.loc[n, pc]:+.2f}" for n in pair])
    table(s, 0.6, 1.9, [1.1, 2.6, 2.5, 2.3], rows, 15, 0.8)
    text(s, 0.6, 6.1, 8.4, 0.5, "A loading is the correlation between a score and one measurement.", 14, GREY)
    points(s, [("3", "Width error 34.3 px", "rebuilt from three scores"),
               ("4", "Width error 18.7 px", "rebuilt from four scores"),
               ("?", "Length was held back", "so predicting it is a fresh test")], x=9.4)


def prediction_slide(s):
    fig = plotting.pcr_comparison_figure(pcr, len(config.PREDICTORS))
    fig.axes[0].set_title("", loc="left")
    picture(s, fig, "slide_11_pcr", 0.4, 1.8, 8.5)
    points(s, [("4", "Four scores: 86.5 px", "better than width alone, 95.1"),
               ("13", "All 13 scores: 64.7 px", "chosen in every training set"),
               ("=", "Same as OLS", "13 scores are the inputs, rotated")])


def answer_slide(s):
    picture(s, plotting.slide_cultivar_error_figure(by_cultivar), "slide_12_cultivar_error", 0.4, 1.6, 8.4)
    points(s, [("1", "Cultivars differ", "all 21 pairs; Dokol width 343 ± 6 px"),
               ("2", "Four scores describe", "90.8% of the variation"),
               ("3", "Prediction needs all 13", "better than width in 4 of 7 cultivars")])
    text(s, 9.15, 6.2, 3.9, 0.6, "Tested on new fruit of these cultivars only.", 13, GREY)


def sources_slide(s):
    text(s, 0.6, 1.35, 12.1, 5.6, [(r, 12, False) for r in references] + [
        ("Methods: STAT 467 course material.", 12, False),
        ("Software: Python with NumPy, pandas, SciPy, scikit-learn, statsmodels and Matplotlib.", 12, False)])


# clock, speaker, step (question number), title, builder, evidence, speaker notes
SLIDES = [
    ("0:00–0:20", "Liza", 0, "How well does width predict length?", title_slide, "Sketch only, no data",
     "Good morning. We are group 31. Look at two dates of the same width. Would you expect them to be equally long? "
     "And would knowing the variety change your answer? Sam first explains what we measured."),
    ("0:20–1:30", "Sam", 0, "From 898 images to 897 usable fruit", data_slide, "Module 01 notebook",
     "The Date Fruit dataset by Koklu and colleagues has 34 image measurements and a cultivar name for each of 898 "
     "fruit. A cultivar is a named variety. There are seven; we will keep coming back to Dokol and Safavi. Width and "
     "length are in pixels.\n\nNothing was missing or repeated. One Safavi object was 2.28 px wide, while the next "
     "narrowest was 228 px, so we removed it as an image error. We kept 11 unusual but plausible fruit.\n\nOur 13 "
     "inputs are width and four summaries of each colour channel. Skewness and kurtosis describe asymmetry and tails. "
     "Length is what we predict, so formulas that use length are left out. Yeo-Johnson reduced the largest skewness "
     "from 4.46 to 0.30, and z-scores put the inputs on one scale.\n\nIf asked: pixel area is our discrete variable, "
     "cultivar the categorical one."),
    ("1:30–2:00", "Sam", 0, "Three questions for the same fruit", questions_slide, "Analysis plan",
     "We ask three questions and answer them at the end. First let us look at how length varies."),
    ("2:00–3:40", "Sam", 1, "Width tracks length closely in Dokol and weakly in Safavi", eda_slide,
     "Module 02 notebook; main_analysis q1",
     "The median length is about 546 px in Dokol and 884 px in Safavi. Some cultivars overlap, especially around "
     "800 px. Would a wider date also be longer inside each cultivar?\n\n[CLICK] The Pearson correlation measures how "
     "close two variables are to a straight line. Over all fruit it is 0.75. It rises to 0.81 in Dokol and falls to "
     "0.11 in Safavi. One line for all fruit can miss the pattern inside a group.\n\nMean RG still correlates with "
     "length after accounting for width, partial r = -0.60, so colour might help. But mean RR and mean RG also "
     "overlap, r = 0.98. Can we simplify them?\n\nIf asked: Iraqi is just as weak, r = 0.08."),
    ("3:40–5:00", "Sam", 1, "Groups differ in spread even after transformation", assumptions_slide,
     "Module 03a notebook",
     "The usual tests assume joint normality and equal covariance inside the cultivars. Lower skewness alone does not "
     "give joint normality: Henze-Zirkler rejects it in all seven. Box's M says the cultivars do not share one "
     "covariance matrix.\n\nSo we estimate each group separately. To see how large a test statistic could be under "
     "equal means, we shift the groups to a common mean and resample fruit inside each group 2,000 times. Petr first "
     "estimates the mean profile of one cultivar."),
    ("5:00–6:30", "Petr", 1, "How precisely do we know the Dokol averages?", dokol_slide,
     "Module 03b notebook, step 1",
     "A mean vector is the list of averages of several variables. Dokol is the largest group, 204 fruit. The mean "
     "width is about 343 px, and the interval reaches about 6 px either way, while single fruit have a standard "
     "deviation of about 31 px. The interval is about the average.\n\nWe report Bonferroni, which splits the 5 percent "
     "error over just these three means. Hotelling's T-squared protects every combination of the means, so it is a "
     "little wider. Both aim for 95 percent simultaneous coverage. With 204 fruit the central limit theorem helps, and "
     "a bootstrap agrees within 0.3 units."),
    ("6:30–7:30", "Petr", 1, "Safavi is wider and has lower channel means", pair_slide,
     "Module 03b notebook, step 3",
     "Now two cultivars. Safavi is about 148 px wider on average and has much lower channel values. The joint test "
     "uses all 13 transformed inputs, with Hotelling's T-squared and a separate covariance for each cultivar. The "
     "statistic is 7,793, far above the bootstrap cutoff of 24. These two looked far apart from the start. Do the "
     "differences extend to all seven, including those whose lengths overlap?"),
    ("7:30–9:00", "Petr", 1, "Cultivar accounts for 89% of the variation in width", seven_slide,
     "Module 03b notebook, steps 4 and 5",
     "MANOVA tests whether all seven mean vectors are equal. Pillai's trace is 2.96. Unequal covariances make the "
     "classical result approximate, and our separate-covariance bootstrap agrees: Wald 31,096 against a cutoff of "
     "124. All 21 pairs differ after the Holm correction, which adjusts for many tests.\n\nEta squared is the share "
     "of variation between groups: 89 percent for transformed width. Some colour measures are large too, but they "
     "move together. How many different patterns are we really seeing?"),
    ("9:00–10:15", "Liza", 2, "How many components should we keep?", count_slide, "Module 04a notebook, scree",
     "Mean RR and mean RG correlate at 0.98. Principal component analysis combines the inputs into uncorrelated "
     "scores. An eigenvalue is the variance of one component. PC3 is above 1, so Kaiser keeps it. It is below what "
     "2,000 simulated datasets of independent variables give, so parallel analysis keeps two. We choose four for "
     "description, because it is the first count that reaches our 90 percent target."),
    ("10:15–11:30", "Liza", 2, "The first two scores reflect colour; width stands out on PC3", loadings_slide,
     "Module 04a notebook, loadings and width errors",
     "A score is one fruit's value on a component. A loading is the correlation between a score and an input. Fruit "
     "with a high PC1 score have high average channel values. PC2 reflects how much colour varies inside a fruit, PC3 "
     "is mostly width, and PC4 adds a small contrast. These readings apply to the pooled data.\n\nThree scores rebuild "
     "width with a mean error of 34.3 px, four with 18.7. Width was an input. Length was held back."),
    ("11:30–13:10", "Liza", 3, "Four scores help, but all 13 predict length best", prediction_slide,
     "Module 04a notebook, pcr-results",
     "Principal component regression is a linear model on the scores. We use five folds balanced by cultivar, so "
     "every fruit is predicted by a model that never saw it. Inside each training set, five more folds choose the "
     "number of scores, and the transformation and components are fitted again.\n\nRMSE is in pixels and weights large "
     "errors more. Width alone gives 95.1, four scores 86.5, ordinary least squares on raw inputs 67.3, and 13 scores "
     "64.7. All five training sets chose 13. With all 13, PCR only rotates the inputs, so it equals ordinary "
     "regression. A component with little variance can still help predict length. Petr shows which cultivars gained."),
    ("13:10–14:00", "Petr", 3, "Safavi gained most; width alone still wins in three cultivars", answer_slide,
     "Module 04a notebook, pcr-cultivars",
     "Safavi first: its width and length barely moved together. Width and colour cut its error from 150 to 75 px. For "
     "Deglet, Rotana and Sogay width alone did slightly better.\n\nSo, the answers. We know the Dokol mean width to "
     "about 6 px, and all cultivar pairs differ. Four scores describe the measurements well. For prediction we keep "
     "all 13. We tested new fruit of these cultivars; a new cultivar is unknown.\n\nIf asked about using the cultivar "
     "name: the name alone gives 62.8 px, with width 56.2, adding colour 55.3. Colour helps when the cultivar is "
     "unknown, mostly because it carries information about the cultivar.\n\nIf asked: after removing cultivar "
     "averages, four components keep 81.5 percent and width moves to PC4. We have no tree or batch numbers, so "
     "independence is an assumption."),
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
        "- Slide 4 reveals the scatterplot on one click; its notes mention that Iraqi is as weak as Safavi.", "",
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

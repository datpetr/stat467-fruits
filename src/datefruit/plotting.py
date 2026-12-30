"""Figure helpers and the one colour palette of the project. Import colours from here; never type hex codes."""

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from cycler import cycler
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
from scipy import stats

from datefruit import config

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
YELLOW, PINK, GREEN, VIOLET = "#eda100", "#e87ba4", "#008300", "#4a3aa7"
INK = "#444444"      # axes-like things only: reference lines and the top join of a tree, never data groups
NEUTRAL = "#bbbbbb"  # background or "before" data
HEATMAP = "Blues"    # shares and counts
DATE_DARK, DATE_LIGHT = "#3b2416", "#c99a6b"  # drawn dates: darker = lower channel RR

PALETTE = [BLUE, ORANGE, AQUA, YELLOW, PINK, GREEN, VIOLET]
GROUP_COLORS = {"Light fruit": BLUE, "Dark fruit": ORANGE,
                "Very dark (mostly Safavi)": ORANGE, "Medium dark (mostly Iraqi, Berhi)": AQUA}
CULTIVAR_COLORS = dict(zip(["DOKOL", "SAFAVI", "ROTANA", "DEGLET", "SOGAY", "IRAQI", "BERHI"], PALETTE))

def by_brightness(k: int) -> list[str]:
    """Colours for k groups ordered from darkest to lightest: darkest orange, lightest blue, the rest in between."""
    return [ORANGE, *[AQUA, YELLOW, PINK, GREEN, VIOLET][: k - 2], BLUE]


matplotlib.rcParams["axes.prop_cycle"] = cycler(color=PALETTE)


def save_figure(fig: Figure, name: str) -> None:
    """Save to figures/<name>.png at 300 dpi."""
    config.FIGURES.mkdir(parents=True, exist_ok=True)
    fig.savefig(config.FIGURES / f"{name}.png", dpi=300, bbox_inches="tight", facecolor="white")


_CORRELATION_COLORS = LinearSegmentedColormap.from_list("pearson_r", [ORANGE, "white", BLUE])
_EDA_CORRELATION_LABELS = {
    config.PCR_TARGET: "Fruit length",
    **dict(zip(config.PREDICTORS, ["Fruit width"] + [
        f"{measure} {channel}"
        for measure in ("Mean", "SD", "Skewness", "Kurtosis")
        for channel in ("RR", "RG", "RB")
    ])),
}


PREDICTOR_LABELS = _EDA_CORRELATION_LABELS  # plain names for the predictors and the target


def skew_before_after_figure(before: pd.DataFrame, after: pd.DataFrame) -> Figure:
    """Module 01: |skewness| of each predictor before and after the transform, one row per variable."""
    skew = pd.DataFrame({
        "Before the transform": before[config.PREDICTORS].skew().abs(),
        "After Yeo-Johnson": after[config.PREDICTORS].skew().abs(),
    }).rename(index=_EDA_CORRELATION_LABELS).iloc[::-1]
    fig, ax = plt.subplots(figsize=(8, 5.5), layout="constrained")
    y = np.arange(len(skew))
    height = 0.4
    for offset, (name, color) in zip((height / 2, -height / 2), (("Before the transform", NEUTRAL), ("After Yeo-Johnson", INK))):
        ax.barh(y + offset, skew[name], height, color=color, label=name)
    ax.axvline(1, color=INK, linewidth=0.8, linestyle="--")
    ax.text(1.05, len(skew) - 0.6, "above 1 = strongly skewed", fontsize=9, color=INK)
    ax.set_yticks(y, skew.index)
    ax.set_xlabel("Skewness, absolute value (0 = symmetric)")
    ax.set_title("The transform removes the long tails", loc="left")
    ax.legend(frameon=False, loc="upper right")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    return fig


# EDA figures (D33): colour has one meaning. Orange = width tells little about length in that cultivar; grey = the rest.
WEAK_WIDTH_R = 0.2
_WEAK_LABEL = f"Width tells little about length (r below {WEAK_WIDTH_R})"
_OTHER_LABEL = "Other cultivars"


def _weak_width(raw: pd.DataFrame) -> set[str]:
    """Cultivars whose width-length correlation is below WEAK_WIDTH_R."""
    return {name for name, fruit in raw.groupby(config.GROUP)
            if fruit["MINOR_AXIS"].corr(fruit[config.PCR_TARGET]) < WEAK_WIDTH_R}


def _weak_legend(fig: Figure) -> None:
    handles = [Line2D([], [], color=color, marker="s", markersize=9, linestyle="none", label=label)
               for color, label in ((ORANGE, _WEAK_LABEL), (NEUTRAL, _OTHER_LABEL))]
    fig.legend(handles=handles, loc="outside lower center", ncols=2, frameon=False)


def _bold_weak(labels, weak: set[str]) -> None:
    """Bold the names of the orange cultivars, so colour is not the only signal."""
    for label in labels:
        if label.get_text().upper() in weak:
            label.set_fontweight("bold")


def eda_target_correlation_figure(
    target_correlations: pd.DataFrame,
    title: str = "What correlates with fruit length (MAJOR_AXIS)?",
    correlation_label: str = "Pearson r",
) -> Figure:
    """Compare length correlations across cultivars on one signed colour scale."""
    fig, ax = plt.subplots(figsize=(13, 5.8), layout="constrained")
    labels = target_correlations.rename(columns=_EDA_CORRELATION_LABELS)
    sns.heatmap(
        labels, cmap=_CORRELATION_COLORS, vmin=-1, vmax=1,
        annot=target_correlations.round(2) + 0.0, fmt=".2f",
        annot_kws={"fontsize": 9, "color": "black"},
        linewidths=0.6, linecolor=NEUTRAL,
        cbar_kws={"label": correlation_label, "ticks": [-1, -0.5, 0, 0.5, 1], "shrink": 0.86},
        ax=ax,
    )
    ax.set_yticklabels([str(name).title() for name in labels.index], rotation=0)
    ax.tick_params(axis="y", length=0)
    ax.tick_params(axis="x", labelrotation=45)
    ax.axhline(1, color=INK, linewidth=1.2)
    ax.set_title(title, loc="left", pad=14)
    return fig


def eda_width_length_bar_figure(width_length_r: pd.Series) -> Figure:
    """Slide chart: the width-length correlation for all fruit, then for each cultivar from strongest to weakest."""
    pooled = width_length_r.loc[["All fruit"]]
    ordered = pd.concat([pooled, width_length_r.drop("All fruit").sort_values(ascending=False)])
    weak = {name for name, r in ordered.items() if r < WEAK_WIDTH_R}
    colors = [ORANGE if name in weak else "white" if name == "All fruit" else NEUTRAL for name in ordered.index]
    labels = [name if name == "All fruit" else name.title() for name in ordered.index]
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    bars = ax.bar(labels, ordered, color=colors, width=0.7)
    bars[0].set_edgecolor(INK)  # outline only: all fruit together is the reference, not a cultivar
    _bold_weak(ax.get_xticklabels(), weak)
    ax.bar_label(bars, fmt="%.2f", padding=3)
    ax.axvline(0.5, color=INK, linewidth=0.8, linestyle="--")
    ax.set(ylim=(0, 1), ylabel="Correlation between width and length (Pearson r)")
    ax.set_title("Width goes with length in Dokol, but hardly in Safavi and Iraqi", loc="left", pad=12)
    ax.spines[["top", "right"]].set_visible(False)
    _weak_legend(fig)
    return fig


def eda_correlation_figure(correlation: pd.DataFrame, title: str) -> Figure:
    """One full correlation matrix with every value, lines separating length, width and the four colour groups."""
    labels = correlation.rename(index=_EDA_CORRELATION_LABELS, columns=_EDA_CORRELATION_LABELS)
    shown = labels.iloc[1:, :-1]  # the lower triangle without its empty first row and last column
    fig, ax = plt.subplots(figsize=(11, 8.5), layout="constrained")
    sns.heatmap(
        shown, mask=np.triu(np.ones(shown.shape, dtype=bool), k=1), cmap=_CORRELATION_COLORS, vmin=-1, vmax=1,
        annot=True, fmt=".2f", annot_kws={"fontsize": 9}, linewidths=0.4, linecolor="white",
        cbar_kws={"label": "Pearson r", "shrink": 0.6}, ax=ax,
    )
    n = len(shown)
    for edge in (1, 2, 5, 8, 11):  # after length, width, mean, standard deviation, skewness
        ax.plot([edge, edge], [edge - 1, n], color="black", linewidth=1.2)
        ax.plot([0, edge], [edge - 1, edge - 1], color="black", linewidth=1.2)  # row i is variable i + 1
    ax.tick_params(length=0)
    ax.tick_params(axis="x", labelrotation=45)
    plt.setp(ax.get_xticklabels(), ha="right")
    ax.tick_params(axis="y", labelrotation=0)
    ax.set_title(title, loc="left", pad=12)
    return fig


def eda_cultivar_figure(raw: pd.DataFrame) -> Figure:
    """Show individual fruit and boxplot summaries in original units. One neutral colour: nothing to highlight."""
    measures = (
        (config.PCR_TARGET, "Fruit length (px)"),
        ("MINOR_AXIS", "Fruit width (px)"),
        ("MeanRR", "Mean colour intensity (RR)"),
    )
    rng = np.random.default_rng(config.SEED)
    fig, axes = plt.subplots(1, 3, figsize=(13, 5), sharey=True, layout="constrained")
    for ax, (column, label) in zip(axes, measures):
        for position, cultivar in enumerate(CULTIVAR_COLORS):
            values = raw.loc[raw[config.GROUP] == cultivar, column]
            jitter = rng.uniform(-0.19, 0.19, len(values))
            ax.scatter(values, position + jitter, s=10, color=NEUTRAL, alpha=0.5, linewidths=0)
            ax.boxplot(
                values, positions=[position], orientation="horizontal", widths=0.48,
                showfliers=False, manage_ticks=False,
                boxprops={"color": INK, "linewidth": 1.4},
                whiskerprops={"color": INK}, capprops={"color": INK},
                medianprops={"color": INK, "linewidth": 1.6},
            )
        ax.set_xlabel(label)
        ax.grid(axis="x", alpha=0.18)
        ax.set_axisbelow(True)
    axes[0].set_yticks(range(len(CULTIVAR_COLORS)), [name.title() for name in CULTIVAR_COLORS])
    axes[0].invert_yaxis()
    fig.suptitle("Fruit size and colour by cultivar")
    return fig


def eda_width_length_figure(raw: pd.DataFrame, fitted_length: pd.Series) -> Figure:
    """Compare width and length on shared axes with the same pooled fit in each panel."""
    fig, grid = plt.subplots(2, 4, figsize=(12, 6), sharex=True, sharey=True, layout="constrained")
    pooled, *cultivar_axes = grid.flat
    width = "MINOR_AXIS"
    target = config.PCR_TARGET
    line = raw[width].sort_values()
    weak = _weak_width(raw)
    for ax, name in zip(cultivar_axes, CULTIVAR_COLORS):
        color = ORANGE if name in weak else NEUTRAL
        fruit = raw.loc[raw[config.GROUP].eq(name)]
        for panel in (pooled, ax):
            panel.scatter(fruit[width], fruit[target], color=color, s=12, alpha=0.65, linewidths=0)
        ax.set_title(f"{name.title()} (n={len(fruit)})", loc="left", fontweight="bold" if name in weak else "normal")
    pooled.set_title(f"All fruit (n={len(raw)})", loc="left")
    for ax in grid.flat:
        ax.plot(line, fitted_length.reindex(line.index), linestyle="--", color=INK, linewidth=1)
        ax.grid(linewidth=0.5, alpha=0.22)
        ax.set_axisbelow(True)
    for ax in grid[-1]:  # not supxlabel: it collides with the legend below
        ax.set_xlabel("Fruit width (px)")
    fig.supylabel("Fruit length (px)")
    fig.suptitle("Fruit length versus width by cultivar\nDashed line shows the fit across all fruit")
    _weak_legend(fig)
    return fig


_QQ_SERIES = (("Raw", "x", 19), ("Transformed", "o", 10))


def individual_skewness_figure(individual: pd.DataFrame) -> Figure:
    """Skewness of every predictor within each cultivar, raw (grey) against transformed (dark, Safavi highlighted)."""
    fig, ax = plt.subplots(figsize=(9, 4.8), layout="constrained")
    spread = np.linspace(-0.12, 0.12, len(config.PREDICTORS))  # small shifts keep the 13 dots apart
    for x, cultivar in enumerate(CULTIVAR_COLORS):
        color = ORANGE if cultivar == "SAFAVI" else INK
        for scale, shift, dot_color in (("Raw", -0.18, NEUTRAL), ("Transformed", 0.18, color)):
            skew = individual.loc[(scale, cultivar), "Skewness"]
            ax.scatter(x + shift + spread, skew, s=26, color=dot_color, alpha=0.85, linewidths=0)
    ax.axhline(0, color=INK, linewidth=1, linestyle="--")
    ax.set_xticks(range(len(CULTIVAR_COLORS)), [name.title() for name in CULTIVAR_COLORS])
    ax.set_ylabel("Skewness within the cultivar (0 = symmetric)")
    ax.set_title("The transformation removes the extreme skewness; the most remains in Safavi", loc="left", pad=12)
    proxies = [Line2D([], [], color=NEUTRAL, marker="o", linestyle="none", label="Raw (left, grey)"),
               Line2D([], [], color=INK, marker="o", linestyle="none", label="Transformed (right, dark)"),
               Line2D([], [], color=ORANGE, marker="o", linestyle="none", label="Transformed, Safavi")]
    ax.legend(handles=proxies, frameon=False, loc="upper right")
    ax.spines[["top", "right"]].set_visible(False)
    return fig


def normal_qq_figure(raw: pd.DataFrame, transformed: pd.DataFrame, cultivar: str) -> Figure:
    """Compare normal Q-Q plots on a common within-cultivar display scale."""
    fig, grid = plt.subplots(4, 4, figsize=(11, 8), layout="constrained")
    axes = grid.ravel()
    labels = ["Fruit width"] + [
        f"{measure} intensity ({channel})"
        for measure in ("Mean", "SD of", "Skew of", "Kurtosis of")
        for channel in ("RR", "RG", "RB")
    ]
    for ax, column, label in zip(axes, config.PREDICTORS, labels):
        for measurements, (name, marker, size), color in zip((raw, transformed), _QQ_SERIES, (NEUTRAL, INK)):
            values = measurements[column]
            scaled = (values - values.mean()) / values.std()
            expected, observed = stats.probplot(scaled, fit=False)
            ax.scatter(expected, observed, s=size, marker=marker, color=color, label=name, alpha=0.65)
        ax.axline((0, 0), slope=1, color=INK, linewidth=0.8, linestyle="--")
        ax.set_title(label, fontsize=9)
    for ax in axes[len(labels):]:
        ax.set_axis_off()
    axes[len(labels)].legend(*axes[0].get_legend_handles_labels(), loc="center", frameon=False)
    fig.supxlabel("Expected standard-normal quantile")
    fig.supylabel("Observed quantile (within-cultivar SDs)")
    fig.suptitle(f"{cultivar.title()} · Normal Q–Q plots")
    return fig


def mahalanobis_qq_figure(distances: dict[tuple[str, str], np.ndarray]) -> Figure:
    """Compare within-cultivar squared distances to a normal-reference curve."""
    fig, grid = plt.subplots(2, 4, figsize=(12, 6), sharex=True, sharey=True, layout="constrained")
    axes = grid.ravel()
    for ax, cultivar in zip(axes, CULTIVAR_COLORS):
        for (scale, marker, size), color in zip(_QQ_SERIES, (NEUTRAL, INK)):
            observed = np.sort(distances[scale, cultivar])
            expected = stats.chi2.ppf(
                (np.arange(len(observed)) + 0.5) / len(observed), len(config.PREDICTORS),
            )
            ax.scatter(expected, observed, s=size, marker=marker, color=color, alpha=0.65)
        ax.axline((0, 0), slope=1, color=INK, linewidth=0.8, linestyle="--")
        ax.set_title(cultivar.title())
    axes[-1].set_axis_off()
    proxies = [
        Line2D([], [], color=color, marker=marker, linestyle="none", label=scale)
        for (scale, marker, _), color in zip(_QQ_SERIES, (NEUTRAL, INK))
    ]
    axes[-1].legend(handles=proxies, loc="center", frameon=False)
    fig.supxlabel("Expected chi-square quantile")
    fig.supylabel("Observed squared Mahalanobis distance")
    fig.suptitle("Joint normality by cultivar before and after transformation")
    return fig


def joint_normality_slide_figure(distances: dict[tuple[str, str], np.ndarray]) -> Figure:
    """Slide chart: transformed data only, all cultivars in one Mahalanobis Q-Q panel."""
    fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
    for cultivar in sorted(CULTIVAR_COLORS, key=lambda name: name == "SAFAVI"):  # Safavi drawn on top
        safavi = cultivar == "SAFAVI"
        observed = np.sort(distances["Transformed", cultivar])
        expected = stats.chi2.ppf((np.arange(len(observed)) + 0.5) / len(observed), len(config.PREDICTORS))
        ax.scatter(expected, observed, s=16, color=ORANGE if safavi else NEUTRAL,
                   alpha=0.7, linewidths=0, label="Safavi" if safavi else "Other cultivars" if cultivar == "DOKOL" else None)
    ax.axline((0, 0), slope=1, color=INK, linewidth=1, linestyle="--", label="Normal data")
    ax.set(xlim=(0, None), ylim=(0, None), xlabel="Squared distance expected if the data were normal",
           ylabel="Observed squared distance from the cultivar centre")
    ax.set_title("The largest distances exceed what normal data would give, most of all in Safavi", loc="left", pad=12)
    ax.legend(frameon=False, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    return fig


def pca_variance_figure(summary: pd.DataFrame) -> Figure:
    """Slide 8. Show the first crossing of the descriptive variance target."""
    cumulative = summary["cumulative_pct"]
    count = cumulative.ge(90).idxmax()
    fig, ax = plt.subplots(figsize=(9.4, 4.6), layout="constrained")
    ax.plot(cumulative.index, cumulative, "o-", color=NEUTRAL, lw=2.8, ms=7,
            markevery=[0, count - 2, count - 1, 6, 9, len(cumulative) - 1])
    ax.plot(count, cumulative[count], "o", color=ORANGE, ms=10, zorder=3)
    ax.axhline(90, color=INK, lw=1.1, linestyle="--", zorder=0)
    ax.vlines(count, 58, cumulative[count], color=INK, lw=1.1, linestyle=":", zorder=0)
    for k, offset in [(count - 1, (-31, -2)), (count, (32, -24))]:
        ax.annotate(f"{cumulative[k]:.1f}%", (k, cumulative[k]), xytext=offset,
                    textcoords="offset points", ha="center", size=13, weight="bold")
    ax.set_title(f"The first {count} components capture {cumulative[count]:.1f}% of the variation",
                 loc="left", weight="bold", fontsize=16, pad=14)
    ax.set(xlim=(0.6, len(cumulative) + 0.3), ylim=(58, 103),
           xticks=[1, count - 1, count, 7, 10, len(cumulative)])
    ax.set_yticks([60, 75, 90, 100], labels=["60%", "75%", "90%", "100%"])
    ax.set_xlabel("Number of components kept", fontsize=13, labelpad=8)
    ax.set_ylabel("Cumulative variance explained", fontsize=13, labelpad=8)
    ax.tick_params(labelsize=12, length=0, pad=7)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


def pcr_comparison_figure(metrics: pd.DataFrame, n_components: int) -> Figure:
    """Slide 9. Compare the same held-out fruit on a common pixel scale."""
    models = ["Width only", "PCR 4", "Raw OLS", f"PCR {n_components}", "Transformed OLS"]
    names = ["Width alone", "PCR with 4 components", "OLS on raw inputs",
             f"PCR with {n_components} components", "OLS on transformed inputs"]
    errors = metrics.loc[models, "RMSE"]
    fig, ax = plt.subplots(figsize=(9.4, 4.6), layout="constrained")
    bars = ax.barh(names, errors, color=[NEUTRAL, NEUTRAL, NEUTRAL, ORANGE, ORANGE], height=0.63)
    ax.bar_label(bars, fmt="%.1f", padding=7, weight="bold", fontsize=13)
    ax.invert_yaxis()
    ax.set_xlim(0, errors.max() * 1.14)
    ax.set_xticks([0, 50, 100])
    ax.tick_params(labelsize=12, length=0, pad=7)
    ax.set_xlabel("Held-out length error (RMSE in pixels, lower is better)",
                  fontsize=12, labelpad=9)
    ax.set_title("Full PCR matches regression on transformed inputs",
                 loc="left", weight="bold", fontsize=15, pad=12)
    ax.spines[["top", "right", "left"]].set_visible(False)
    return fig


def pcr_colour_group_figure(groups: pd.DataFrame) -> Figure:
    """Held-out error when one group of colour measurements joins width; only the best group is highlighted."""
    errors = groups["Width + group"].drop("Width only").sort_values()
    baseline = groups.loc["Width only", "Width + group"]
    names = [f"Width + {name.lower()}" for name in errors.index]
    fig, ax = plt.subplots(figsize=(8, 4.2), layout="constrained")
    bars = ax.barh(names, errors, color=[ORANGE] + [NEUTRAL] * (len(errors) - 1), height=0.65)
    ax.bar_label(bars, fmt="%.1f", padding=5)
    ax.axvline(baseline, color=INK, linewidth=1, linestyle="--")
    ax.text(baseline + 1, -0.45, f"Width alone {baseline:.1f}", fontsize=9, color=INK, va="center")
    ax.invert_yaxis()
    ax.get_yticklabels()[0].set_fontweight("bold")
    ax.set_xlim(0, baseline * 1.25)
    ax.set_xlabel("Length error on held-out fruit (RMSE in pixels, lower is better)")
    ax.set_title(f"{errors.index[0]} of colour adds the most to width", loc="left", pad=12)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


def mean_region_figure(outline: pd.DataFrame, intervals: pd.DataFrame, labels: tuple[str, str]) -> Figure:
    """Module 03b: joint 95% T2 region for two means, with the Bonferroni interval of each (dashed box)."""
    x, y = outline.columns
    fig, ax = plt.subplots(figsize=(7, 5), layout="constrained")
    ax.fill(outline[x], outline[y], color=NEUTRAL, alpha=0.6, label="95% joint region")
    low, high = intervals.bonf_low, intervals.bonf_high
    ax.plot([low[x], high[x], high[x], low[x], low[x]], [low[y], low[y], high[y], high[y], low[y]],
            color=INK, linestyle="--", linewidth=1, label="Bonferroni interval for each mean")
    ax.plot(intervals["mean"][x], intervals["mean"][y], "o", color="black", label="observed mean")
    for value in (low[x], high[x]):
        ax.annotate(f"{value:.1f}", (value, low[y]), textcoords="offset points", xytext=(0, -14), ha="center")
    for value in (low[y], high[y]):
        ax.annotate(f"{value:.1f}", (low[x], value), textcoords="offset points", xytext=(-6, -3), ha="right")
    ax.margins(0.18)
    ax.set_xlabel(labels[0])
    ax.set_ylabel(labels[1])
    ax.legend(frameon=False, loc="upper right", fontsize=9)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    return fig


def mean_difference_figure(table: pd.DataFrame, title: str) -> Figure:
    """Module 03b: difference of two mean vectors, one row per variable, with simultaneous intervals. A variable
    whose interval contains zero is drawn hollow."""
    table = table.sort_values("difference").rename(index=PREDICTOR_LABELS)
    fig, ax = plt.subplots(figsize=(8, 5.5), layout="constrained")
    for row, r in enumerate(table.itertuples()):
        ax.plot([r.low, r.high], [row, row], color=INK, linewidth=2)
        ax.plot(r.difference, row, "o", color="white" if r.low <= 0 <= r.high else INK, markeredgecolor=INK)
    ax.axvline(0, color=INK, linewidth=0.8, linestyle="--")
    ax.set_yticks(range(len(table)), table.index)
    ax.set_xlabel("Dokol mean minus Safavi mean, in standard deviations of all fruit (0 = no difference)")
    ax.set_title(title, loc="left")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    return fig


def _plain_axes(ax) -> None:
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(length=0, pad=6)


def slide_length_figure(raw: pd.DataFrame) -> Figure:
    """Slide 4, first view: length by cultivar, shortest median first. Neutral boxes (D34); the pair followed
    through the talk is bold."""
    groups = raw.groupby(config.GROUP)[config.PCR_TARGET]
    order = groups.median().sort_values().index
    fig, ax = plt.subplots(figsize=(6, 4.8), layout="constrained")
    ax.boxplot([groups.get_group(name) for name in order], orientation="horizontal", widths=0.55,
               patch_artist=True, boxprops={"facecolor": NEUTRAL, "edgecolor": INK},
               medianprops={"color": "black", "linewidth": 2}, whiskerprops={"color": INK},
               capprops={"color": INK}, flierprops={"markersize": 3, "markeredgecolor": INK})
    ax.set_yticks(range(1, len(order) + 1), [name.title() for name in order], fontsize=13)
    for label in ax.get_yticklabels():
        if label.get_text() in ("Dokol", "Safavi"):
            label.set_fontweight("bold")
    ax.invert_yaxis()
    ax.set_xlabel("Fruit length (pixels)", fontsize=13)
    _plain_axes(ax)
    return fig


def slide_width_length_figure(raw: pd.DataFrame) -> Figure:
    """Slide 4, second view: width against length; Dokol (tight line) and Safavi (flat line) highlighted."""
    width, target = "MINOR_AXIS", config.PCR_TARGET
    fig, ax = plt.subplots(figsize=(6, 4.8), layout="constrained")
    pair = {"DOKOL": BLUE, "SAFAVI": ORANGE}
    other = raw[~raw[config.GROUP].isin(pair)]
    ax.scatter(other[width], other[target], s=10, color=NEUTRAL, linewidths=0, label="Other cultivars")
    for name, color in pair.items():
        fruit = raw[raw[config.GROUP] == name]
        ax.scatter(fruit[width], fruit[target], s=10, color=color, alpha=0.6, linewidths=0,
                   label=f"{name.title()}  r = {fruit[width].corr(fruit[target]):.2f}")
        x = np.array([fruit[width].min(), fruit[width].max()])
        ax.plot(x, np.polyval(np.polyfit(fruit[width], fruit[target], 1), x), color="black", linewidth=2)
    x = np.array([raw[width].min(), raw[width].max()])
    ax.plot(x, np.polyval(np.polyfit(raw[width], raw[target], 1), x), "--", color=INK, linewidth=1.3,
            label=f"All fruit  r = {raw[width].corr(raw[target]):.2f}")
    ax.set_xlabel("Fruit width (pixels)", fontsize=13)
    ax.set_ylabel("Fruit length (pixels)", fontsize=13)
    ax.legend(frameon=False, fontsize=11, loc="lower right", markerscale=1.8)
    _plain_axes(ax)
    return fig


def slide_eta2_figure(eta2: pd.Series) -> Figure:
    """Slide 8: share of variation between cultivars, the three largest and the smallest; width highlighted."""
    eta2 = eta2.sort_values(ascending=False)
    shown = pd.concat([eta2.head(3), eta2.tail(1)])
    fig, ax = plt.subplots(figsize=(8.2, 4.4), layout="constrained")
    bars = ax.barh([PREDICTOR_LABELS[name] for name in shown.index], 100 * shown,
                   color=[ORANGE] + [NEUTRAL] * 3, height=0.62)
    ax.bar_label(bars, fmt="%.0f%%", padding=6, fontsize=14, weight="bold")
    ax.invert_yaxis()
    ax.set(xlim=(0, 100), xticks=[])
    ax.set_xlabel("Share of variation that lies between cultivars", fontsize=13)
    ax.tick_params(labelsize=13)
    _plain_axes(ax)
    ax.spines["bottom"].set_visible(False)
    return fig


def slide_scree_figure(eigenvalue: pd.Series) -> Figure:
    """Slide 9: scree plot with the Kaiser line."""
    fig, ax = plt.subplots(figsize=(8.2, 4.6), layout="constrained")
    ax.plot(eigenvalue.index, eigenvalue, "o-", color=INK, linewidth=2)
    ax.axhline(1, color=INK, linewidth=1, linestyle="--")
    ax.text(13, 1.15, "eigenvalue 1", ha="right", color=INK, fontsize=12)
    for k in (1, 2, 3):
        ax.annotate(f"{eigenvalue[k]:.3f}", (k, eigenvalue[k]), xytext=(8, 4), textcoords="offset points",
                    fontsize=12, weight="bold")
    ax.set(xticks=eigenvalue.index, ylim=(0, 9.3))
    ax.set_xlabel("Principal component", fontsize=13)
    ax.set_ylabel("Eigenvalue", fontsize=13)
    _plain_axes(ax)
    return fig


def slide_cultivar_error_figure(by_cultivar: pd.DataFrame) -> Figure:
    """Slide 12: held-out length error per cultivar, width alone against PCR; Safavi (largest gain) highlighted."""
    table = by_cultivar.assign(gain=by_cultivar["Width only RMSE"] - by_cultivar["Selected PCR RMSE"])
    table = table.sort_values("gain")
    fig, ax = plt.subplots(figsize=(8.2, 4.8), layout="constrained")
    for row, (name, r) in enumerate(table.iterrows()):
        color = ORANGE if name == "SAFAVI" else INK
        width_only, pcr = r["Width only RMSE"], r["Selected PCR RMSE"]
        ax.plot([width_only, pcr], [row, row], color=color, linewidth=1.5)
        ax.plot(width_only, row, "o", markersize=9, markerfacecolor="white", markeredgecolor=color,
                markeredgewidth=2, label="Width alone" if row == 0 else None)
        ax.plot(pcr, row, "s", markersize=8, color=color, label="PCR, 13 scores" if row == 0 else None)
        if name == "SAFAVI":
            for value in (width_only, pcr):
                ax.annotate(f"{value:.1f}", (value, row), xytext=(0, 10), textcoords="offset points",
                            ha="center", weight="bold", fontsize=12)
    ax.set_yticks(range(len(table)), [name.title() for name in table.index], fontsize=13)
    ax.get_yticklabels()[-1].set_fontweight("bold")
    ax.set(xlim=(40, 165), ylim=(-0.5, len(table) - 0.2))
    ax.set_xlabel("Length error on held-out fruit (RMSE in pixels, lower is better)", fontsize=13)
    ax.legend(frameon=False, fontsize=12, loc="lower right")
    _plain_axes(ax)
    return fig


def slide_interval_figure(intervals: pd.DataFrame) -> Figure:
    """Slide 6: Bonferroni (ours, dark) and T2 simultaneous (grey) intervals for three Dokol means."""
    fig, axes = plt.subplots(3, 1, figsize=(8.2, 5.2), layout="constrained")
    for ax, name in zip(axes, config.ONE_SAMPLE_VARS):
        r = intervals.loc[name]
        for y, key, color in ((1, "bonf", INK), (0, "t2", NEUTRAL)):
            low, high = r[f"{key}_low"], r[f"{key}_high"]
            ax.plot([low, high], [y, y], color=color, linewidth=6, solid_capstyle="butt")
            ax.plot(r["mean"], y, "o", color="black", markersize=8)
            for value, align, shift in ((low, "right", -6), (high, "left", 6)):
                ax.annotate(f"{value:.1f}", (value, y), xytext=(shift, 0), textcoords="offset points",
                            ha=align, va="center", fontsize=13, weight="bold" if key == "bonf" else "normal")
        half = (r["t2_high"] - r["t2_low"]) / 2
        ax.set(xlim=(r["t2_low"] - 0.3 * half, r["t2_high"] + 0.3 * half), ylim=(-0.6, 1.6), xticks=[])
        ax.set_yticks([1, 0], ["Bonferroni (ours)", "T² simultaneous"], fontsize=12)
        ax.get_yticklabels()[0].set_fontweight("bold")
        ax.set_title(PREDICTOR_LABELS[name] + (" (pixels)" if name == "MINOR_AXIS" else ""), loc="left",
                     fontsize=14, weight="bold")
        ax.tick_params(length=0)
        ax.spines[["top", "right", "bottom", "left"]].set_visible(False)
    return fig


def slide_loadings_figure(loadings: pd.DataFrame) -> Figure:
    """Slide 10: the two loadings that give each of the four components its reading."""
    pairs = {"PC1": ("MeanRR", "MeanRG"), "PC2": ("StdDevRG", "StdDevRB"),
             "PC3": ("MINOR_AXIS", "KurtosisRB"), "PC4": ("KurtosisRR", "MINOR_AXIS")}
    fig, axes = plt.subplots(4, 1, figsize=(8.2, 5.2), sharex=True, layout="constrained")
    for ax, (pc, names) in zip(axes, pairs.items()):
        values = [loadings.loc[name, pc] for name in names]
        bars = ax.barh([PREDICTOR_LABELS[name] for name in names], values,
                       color=[ORANGE if name == "MINOR_AXIS" else NEUTRAL for name in names], height=0.7)
        ax.bar_label(bars, fmt="%+.2f", padding=4, fontsize=12, weight="bold")
        ax.invert_yaxis()
        ax.axvline(0, color=INK, linewidth=0.8)
        ax.set(xlim=(-0.55, 1.1), xticks=[])
        ax.set_title(pc, loc="left", fontsize=13, weight="bold")
        ax.tick_params(length=0, labelsize=12)
        ax.spines[["top", "right", "bottom", "left"]].set_visible(False)
    return fig

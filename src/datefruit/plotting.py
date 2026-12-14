"""Figure helpers and the one colour palette of the project. Import colours from here; never type hex codes."""

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from cycler import cycler
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
from scipy import stats

from datefruit import config

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
YELLOW, PINK, GREEN, VIOLET = "#eda100", "#e87ba4", "#008300", "#4a3aa7"
INK = "#444444"      # axes-like things only: reference lines and the top join of a tree, never data groups
NEUTRAL = "#bbbbbb"  # background or "before" data
HEATMAP = "Blues"    # shares and counts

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


def eda_correlation_figure(correlation: pd.DataFrame) -> Figure:
    """Plot the lower triangle of the predictor correlations."""
    labels = ["Fruit width"] + [
        f"{measure} {channel}"
        for measure in ("Mean", "SD", "Skewness", "Kurtosis")
        for channel in ("RR", "RG", "RB")
    ]
    fig, ax = plt.subplots(figsize=(10, 8), layout="constrained")
    sns.heatmap(
        correlation, mask=np.triu(np.ones(correlation.shape, dtype=bool)),
        cmap=HEATMAP, vmin=-1, vmax=1, square=True, linewidths=0.4,
        xticklabels=labels, yticklabels=labels, cbar_kws={"label": "Pearson correlation"},
        ax=ax,
    )
    ax.set_title("Correlations among fruit width and colour measurements", pad=14)
    ax.tick_params(axis="y", labelrotation=0)
    return fig


def eda_cultivar_figure(raw: pd.DataFrame) -> Figure:
    """Show individual fruit and boxplot summaries in original units."""
    measures = (
        (config.PCR_TARGET, "Fruit length (px)"),
        ("MINOR_AXIS", "Fruit width (px)"),
        ("MeanRR", "Mean colour intensity (RR)"),
    )
    rng = np.random.default_rng(config.SEED)
    fig, axes = plt.subplots(1, 3, figsize=(13, 5), sharey=True, layout="constrained")
    for ax, (column, label) in zip(axes, measures):
        for position, (cultivar, color) in enumerate(CULTIVAR_COLORS.items()):
            values = raw.loc[raw[config.GROUP] == cultivar, column]
            jitter = rng.uniform(-0.19, 0.19, len(values))
            ax.scatter(values, position + jitter, s=10, color=color, alpha=0.25, linewidths=0)
            ax.boxplot(
                values, positions=[position], orientation="horizontal", widths=0.48,
                showfliers=False, manage_ticks=False,
                boxprops={"color": color, "linewidth": 1.4},
                whiskerprops={"color": color}, capprops={"color": color},
                medianprops={"color": INK, "linewidth": 1.6},
            )
        ax.set_xlabel(label)
        ax.grid(axis="x", alpha=0.18)
        ax.set_axisbelow(True)
    axes[0].set_yticks(range(len(CULTIVAR_COLORS)), [name.title() for name in CULTIVAR_COLORS])
    axes[0].invert_yaxis()
    fig.suptitle("Fruit size and colour by cultivar")
    return fig


_QQ_SERIES = (("Raw", "x", 19), ("Transformed", "o", 10))


def normal_qq_figure(raw: pd.DataFrame, transformed: pd.DataFrame, cultivar: str) -> Figure:
    """Compare normal Q-Q plots on a common within-cultivar display scale."""
    fig, grid = plt.subplots(4, 4, figsize=(11, 8), layout="constrained")
    axes = grid.ravel()
    labels = ["Fruit width"] + [
        f"{measure} intensity ({channel})"
        for measure in ("Mean", "SD of", "Skew of", "Kurtosis of")
        for channel in ("RR", "RG", "RB")
    ]
    color = CULTIVAR_COLORS[cultivar.upper()]
    for ax, column, label in zip(axes, config.PREDICTORS, labels):
        for measurements, (name, marker, size) in zip((raw, transformed), _QQ_SERIES):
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
    for ax, (cultivar, color) in zip(axes, CULTIVAR_COLORS.items()):
        for scale, marker, size in _QQ_SERIES:
            observed = np.sort(distances[scale, cultivar])
            expected = stats.chi2.ppf(
                (np.arange(len(observed)) + 0.5) / len(observed), len(config.PREDICTORS),
            )
            ax.scatter(expected, observed, s=size, marker=marker, color=color, alpha=0.65)
        ax.axline((0, 0), slope=1, color=INK, linewidth=0.8, linestyle="--")
        ax.set_title(cultivar.title())
    axes[-1].set_axis_off()
    proxies = [
        Line2D([], [], color=INK, marker=marker, linestyle="none", label=scale)
        for scale, marker, _ in _QQ_SERIES
    ]
    axes[-1].legend(handles=proxies, loc="center", frameon=False)
    fig.supxlabel("Expected chi-square quantile")
    fig.supylabel("Observed squared Mahalanobis distance")
    fig.suptitle("Joint normality by cultivar before and after transformation")
    return fig

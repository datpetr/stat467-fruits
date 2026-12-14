"""Figure helpers and the one colour palette of the project. Import colours from here; never type hex codes."""

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from cycler import cycler
from matplotlib.figure import Figure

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

"""All figures. Every function takes data, returns a matplotlib Figure and
never calls plt.show(). Save with save_figure().
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.figure import Figure

from skillcraft import config


def set_style() -> None:
    """One style for all figures: same fonts, sizes and palette."""
    sns.set_theme(style="whitegrid", context="talk", palette="colorblind")
    plt.rcParams.update({"figure.dpi": 100, "savefig.dpi": 300})


def save_figure(fig: Figure, name: str) -> None:
    """Save to figures/<name>.png at 300 dpi."""
    config.FIGURES.mkdir(exist_ok=True)
    fig.savefig(config.FIGURES / f"{name}.png", bbox_inches="tight")


# Module 02
def plot_hist_before_after(df_raw: pd.DataFrame, df_z: pd.DataFrame) -> Figure:
    """Histogram of each behaviour and background variable before and after the
    transform, side by side, three variables per row."""
    variables = config.BEHAVIOUR_VARS + config.BACKGROUND_VARS
    n_rows = (len(variables) + 2) // 3
    fig, axes = plt.subplots(n_rows, 6, figsize=(30, 4 * n_rows))
    for i, var in enumerate(variables):
        ax_before = axes[i // 3, 2 * (i % 3)]
        ax_after = axes[i // 3, 2 * (i % 3) + 1]
        ax_before.hist(df_raw[var].dropna(), bins=40, color="C0")
        ax_after.hist(df_z[var].dropna(), bins=40, color="C1")
        ax_before.set_title(f"{var}: raw", fontsize=14)
        ax_after.set_title(f"{var}: transformed", fontsize=14)
        for ax in (ax_before, ax_after):
            ax.tick_params(labelsize=10)
    fig.tight_layout()
    return fig


def plot_corr_heatmap(df_z: pd.DataFrame) -> Figure:
    """Lower triangle of the Pearson correlation matrix of the columns of df_z."""
    corr = df_z.corr()
    upper = np.triu(np.ones(corr.shape, dtype=bool))
    fig, ax = plt.subplots(figsize=(16, 13))
    sns.heatmap(
        corr,
        mask=upper,
        vmin=-1,
        vmax=1,
        cmap="vlag",
        annot=True,
        fmt=".2f",
        annot_kws={"size": 10},
        square=True,
        ax=ax,
    )
    ax.tick_params(labelsize=12)
    fig.tight_layout()
    return fig


def plot_violins_by_league(
    df_raw: pd.DataFrame,
    variables: list[str],
    groups: pd.Series,
    show_gm_pro: bool = False,
) -> Figure:
    """One violin panel per variable, groups on the x axis, raw units.

    groups: league_group (7) or league_names (8). show_gm_pro adds the merged
    GrandMaster and Pro games as an orange violin on the right (8 leagues only).
    Quartiles drawn inside, no density beyond the observed range.
    """
    labels = list(groups.cat.categories)
    x = groups.astype(str).to_numpy()
    data = df_raw[variables]
    if show_gm_pro:
        merged_label = config.LEAGUE_GROUP_LABELS[-1]
        top = groups.isin(config.LEAGUE_LABELS[6:]).to_numpy()
        x = np.concatenate([x, np.full(top.sum(), merged_label)])
        data = pd.concat([data, data[top]])
        labels.append(merged_label)
    palette = {label: "C0" for label in labels}
    if show_gm_pro:
        palette[merged_label] = "C1"
    n_rows = (len(variables) + 2) // 3
    fig, axes = plt.subplots(n_rows, 3, figsize=(24, 6 * n_rows), squeeze=False)
    for ax, var in zip(axes.flat, variables, strict=False):
        sns.violinplot(
            x=x,
            y=data[var].to_numpy(),
            order=labels,
            hue=x,
            hue_order=labels,
            palette=palette,
            legend=False,
            cut=0,
            inner="quart",
            density_norm="width",
            ax=ax,
        )
        if show_gm_pro:
            ax.axvline(len(labels) - 1.5, color="grey", linestyle=":")
        ax.set_title(var)
        ax.set_xlabel("")
        ax.set_ylabel("")
        ax.tick_params(axis="x", labelsize=12, rotation=30)
        ax.tick_params(axis="y", labelsize=12)
    for ax in axes.flat[len(variables) :]:
        ax.set_visible(False)
    fig.tight_layout()
    return fig


# Module 03b
def plot_ci(ci: pd.DataFrame) -> Figure:
    raise NotImplementedError


# Module 04a / 04b
def plot_scree(eigen: pd.DataFrame, parallel) -> Figure:
    raise NotImplementedError


def plot_biplot(df_z: pd.DataFrame) -> Figure:
    raise NotImplementedError


def plot_pcr_cv(pcr: pd.DataFrame) -> Figure:
    raise NotImplementedError


def plot_loadings(loadings: pd.DataFrame, title: str) -> Figure:
    raise NotImplementedError


# Module 05a/05b
def plot_confusion(confusion: pd.DataFrame) -> Figure:
    raise NotImplementedError


def plot_discriminant(df_z: pd.DataFrame) -> Figure:
    raise NotImplementedError


# Module 06
def plot_elbow_silhouette(selection: pd.DataFrame) -> Figure:
    raise NotImplementedError


def plot_dendrogram(linkage_matrix) -> Figure:
    raise NotImplementedError

"""All figures. Every function takes data, returns a matplotlib Figure and
never calls plt.show(). Save with save_figure().
"""

import matplotlib.pyplot as plt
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
    raise NotImplementedError


def plot_corr_heatmap(df_z: pd.DataFrame) -> Figure:
    raise NotImplementedError


def plot_boxplots_by_league(df_raw: pd.DataFrame, variables: list[str]) -> Figure:
    raise NotImplementedError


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

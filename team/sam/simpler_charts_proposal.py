"""Proposal for modules 02 and 03a (from Petr): simpler slide versions of two charts.

Run: uv run python team/sam/simpler_charts_proposal.py
  -> team/sam/length_by_width_proposal.png  (one panel instead of 8)
  -> team/sam/mvn_qq_proposal.png           (transformed data only, readable scale)
To use them: move the drawing parts into functions in src/datefruit/plotting.py and call them from the notebooks.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

from datefruit import analysis, config, plotting

HERE = Path(__file__).parent
raw = pd.read_csv(config.CLEAN_RAW)
transformed = pd.read_csv(config.CLEAN_Z)
width, length, group = "MINOR_AXIS", config.PCR_TARGET, config.GROUP


def tidy(ax):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


# 1. Length versus width: all fruit in one panel, one short fitted line per cultivar.
fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
for cultivar, color in plotting.CULTIVAR_COLORS.items():
    fruit = raw.loc[raw[group].eq(cultivar)]
    ax.scatter(fruit[width], fruit[length], s=10, color=color, alpha=0.35, linewidths=0)
    slope, intercept = np.polyfit(fruit[width], fruit[length], 1)
    xs = np.array([fruit[width].quantile(0.05), fruit[width].quantile(0.95)])
    ax.plot(xs, intercept + slope * xs, color=color, linewidth=3, label=cultivar.title())
ax.set_xlabel("Fruit width (px)")
ax.set_ylabel("Fruit length (px)")
ax.set_title("Wider fruit are longer, but the slope differs by cultivar", loc="left")
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(1, 1))
tidy(ax)
fig.savefig(HERE / "length_by_width_proposal.png", dpi=150)

# 2. Joint normality: transformed data only, all cultivars in one panel, scale cut at 60.
cap = 60
fig, ax = plt.subplots(figsize=(7, 5), layout="constrained")
above = {}
for cultivar, color in plotting.CULTIVAR_COLORS.items():
    values = transformed.loc[transformed[group].eq(cultivar), config.PREDICTORS].to_numpy()
    observed = np.sort(analysis.mahalanobis_distances(values))
    expected = stats.chi2.ppf((np.arange(len(observed)) + 0.5) / len(observed), len(config.PREDICTORS))
    keep = observed <= cap
    above[cultivar.title()] = int((~keep).sum())
    ax.scatter(expected[keep], observed[keep], s=10, color=color, alpha=0.6, label=cultivar.title())
ax.axline((0, 0), slope=1, color=plotting.INK, linewidth=1, linestyle="--")
ax.set_ylim(0, cap)
ax.set_xlabel("Expected value if the data were normal")
ax.set_ylabel("Observed squared distance from the cultivar centre")
ax.set_title("Most fruit follow the line; the upper tail bends away", loc="left")
note = ", ".join(f"{name} {n}" for name, n in above.items() if n)
ax.text(0.02, 0.97, f"Fruit above {cap}, not shown: {note or 'none'}", transform=ax.transAxes, va="top", fontsize=9)
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(1, 1))
tidy(ax)
fig.savefig(HERE / "mvn_qq_proposal.png", dpi=150)
print("above the cap:", above)

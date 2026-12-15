"""Proposal for module 02 (from Petr): a simpler chart instead of the 8 x 13 correlation heatmap.

Run: uv run python team/sam/corr_length_proposal.py  -> writes team/sam/corr_length_proposal.png
To use it: move the drawing part into a function in src/datefruit/plotting.py and call it from the notebook.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from datefruit import config, plotting

raw = pd.read_csv(config.CLEAN_RAW)
target = config.PCR_TARGET
columns = [target, *config.PREDICTORS]

# The three colour channels behave almost the same, so average them per measurement type.
families = {
    "Fruit width": ["MINOR_AXIS"],
    "Colour brightness": ["MeanRR", "MeanRG", "MeanRB"],
    "Colour spread (SD)": ["StdDevRR", "StdDevRG", "StdDevRB"],
    "Colour skewness": ["SkewRR", "SkewRG", "SkewRB"],
    "Colour kurtosis": ["KurtosisRR", "KurtosisRG", "KurtosisRB"],
}

# All fruit together: ordinary correlation.
pooled_r = raw[columns].corr()[target]
# Inside cultivars: subtract each cultivar's mean first, then correlate (pooled within-cultivar r).
centred = raw[columns] - raw.groupby(config.GROUP)[columns].transform("mean")
within_r = centred.corr()[target]

table = pd.DataFrame({
    "All fruit together": {name: pooled_r[cols].mean() for name, cols in families.items()},
    "Inside each cultivar": {name: within_r[cols].mean() for name, cols in families.items()},
})
print(table.round(2).to_string())

fig, ax = plt.subplots(figsize=(8, 4))
x = np.arange(len(table))
width = 0.38
colors = {"All fruit together": plotting.VIOLET, "Inside each cultivar": plotting.AQUA}
for offset, column in zip((-width / 2, width / 2), table.columns):
    bars = ax.bar(x + offset, table[column], width, color=colors[column], label=column)
    ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=9)
ax.axhline(0, color=plotting.INK, lw=0.8)
ax.set_xticks(x, [name.replace(" ", "\n", 1) for name in table.index])
ax.set_ylabel("Correlation with fruit length")
ax.set_ylim(-0.7, 0.95)
ax.set_title("Width goes with length even inside a cultivar; colour does not", loc="left")
ax.legend(frameon=False, loc="upper right")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
fig.tight_layout()
fig.savefig(Path(__file__).with_suffix(".png"), dpi=150)

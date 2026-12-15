"""Proposal for module 02 (from Petr): a simple chart instead of the 8 panels of 13 x 13 predictor correlations.

Run: uv run python team/sam/corr_overlap_proposal.py  -> writes team/sam/corr_overlap_proposal.png
Same style as corr_length_proposal.png, so the two can sit side by side on the EDA slide.
"""
import itertools
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from datefruit import config, plotting

raw = pd.read_csv(config.CLEAN_RAW)
P = config.PREDICTORS

# All fruit together: ordinary correlation. Inside cultivars: subtract each cultivar's mean first.
pooled = raw[P].corr()
within = (raw[P] - raw.groupby(config.GROUP)[P].transform("mean")).corr()


def pair_type(a: str, b: str) -> str:
    if "MINOR_AXIS" in (a, b):
        return "Width and colour"
    if a[:-2] == b[:-2]:  # e.g. MeanRR and MeanRG: same measure, other channel
        return "Same colour measure,\nother channel"
    return "Different colour\nmeasures"


pairs = pd.DataFrame(
    [(pair_type(a, b), abs(pooled.loc[a, b]), abs(within.loc[a, b])) for a, b in itertools.combinations(P, 2)],
    columns=["type", "All fruit together", "Inside each cultivar"],
)
order = ["Same colour measure,\nother channel", "Different colour\nmeasures", "Width and colour"]
table = pairs.groupby("type")[["All fruit together", "Inside each cultivar"]].mean().reindex(order)
counts = pairs["type"].value_counts().reindex(order)
print(table.round(2).to_string())
print("pairs with |r| > 0.8:", int((pairs["All fruit together"] > 0.8).sum()), "together,",
      int((pairs["Inside each cultivar"] > 0.8).sum()), "inside cultivars")

fig, ax = plt.subplots(figsize=(8, 4))
x = np.arange(len(table))
width = 0.38
colors = {"All fruit together": plotting.VIOLET, "Inside each cultivar": plotting.AQUA}
for offset, column in zip((-width / 2, width / 2), table.columns):
    bars = ax.bar(x + offset, table[column], width, color=colors[column], label=column)
    ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=9)
ax.set_xticks(x, [f"{name}\n({counts[name]} pairs)" for name in table.index])
ax.set_ylabel("Average |correlation| between two predictors")
ax.set_ylim(0, 1)
ax.set_title("The colour channels repeat each other, even inside a cultivar", loc="left")
ax.legend(frameon=False, loc="upper right")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
fig.tight_layout()
fig.savefig(Path(__file__).with_suffix(".png"), dpi=150)

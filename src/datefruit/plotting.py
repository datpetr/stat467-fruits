"""Figure helpers and the one colour palette of the project. Import colours from here; never type hex codes."""

import matplotlib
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

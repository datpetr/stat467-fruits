"""Figure helpers. Suggested: white background, labelled axes with units."""

from matplotlib.figure import Figure

from datefruit import config


def save_figure(fig: Figure, name: str) -> None:
    """Save to figures/<name>.png at 300 dpi."""
    config.FIGURES.mkdir(parents=True, exist_ok=True)
    fig.savefig(config.FIGURES / f"{name}.png", dpi=300, bbox_inches="tight", facecolor="white")

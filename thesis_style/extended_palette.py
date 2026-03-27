import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from cycler import cycler

# -------------------------------------------------------
# Raw color list (index-addressable for backwards compat)
# -------------------------------------------------------
colors = [
    "#241522",  # 0  VOID    — near-black background
    "#2F1B2E",  # 1  SHADOW  — dark purple, edges/outlines
    "#5C223A",  # 2  WINE    — deep wine/burgundy
    "#7A3558",  # 3  BERRY   — medium purple-red, primary series
    "#7E4A72",  # 4  PLUM    — medium purple, secondary series
    "#B06786",  # 5  ROSE    — pink-mauve, tertiary series
    "#9A7CA6",  # 6  MAUVE   — muted lavender
    "#C6AFCB",  # 7  PALE    — light mauve
    "#D4E6F2",  # 8  MIST    — light blue-grey
    "#EAF3F8",  # 9  FROST   — near-white, label text
    "#2F5D73",  # 10 TEAL    — deep teal, complementary accent
    "#1F3B4D",  # 11 DEEP    — very dark teal
]

# -------------------------------------------------------
# Named constants
# -------------------------------------------------------
VOID   = colors[0]
SHADOW = colors[1]
WINE   = colors[2]
BERRY  = colors[3]
PLUM   = colors[4]
ROSE   = colors[5]
MAUVE  = colors[6]
PALE   = colors[7]
MIST   = colors[8]
FROST  = colors[9]
TEAL   = colors[10]
DEEP   = colors[11]

# -------------------------------------------------------
# Categorical palette — six perceptually distinct colors
# ordered for maximum contrast between adjacent series
# -------------------------------------------------------
categorical = [BERRY, TEAL, ROSE, PLUM, WINE, MAUVE]

# -------------------------------------------------------
# Colormaps
# -------------------------------------------------------

# Sequential: full palette dark→light (original)
nocturne_cmap = LinearSegmentedColormap.from_list(
    "nocturne", colors, N=256
)

# Diverging: teal ↔ berry through near-white midpoint
nocturne_div = LinearSegmentedColormap.from_list(
    "nocturne_div", [TEAL, MIST, BERRY], N=256
)

# Light sequential: frost → rose → berry (less aggressive darks)
nocturne_light = LinearSegmentedColormap.from_list(
    "nocturne_light", [FROST, PALE, MAUVE, ROSE, BERRY], N=256
)

# Register all cmaps so they're accessible as strings in matplotlib
for _cmap in (nocturne_cmap, nocturne_div, nocturne_light):
    try:
        plt.colormaps.register(_cmap)
    except ValueError:
        pass  # already registered in a previous import

# -------------------------------------------------------
# Utilities
# -------------------------------------------------------

def get_colors(n: int) -> list[str]:
    """Return n evenly-spaced hex colors sampled from nocturne_cmap."""
    import numpy as np
    positions = np.linspace(0, 1, n)
    return [
        "#{:02x}{:02x}{:02x}".format(
            int(r * 255), int(g * 255), int(b * 255)
        )
        for r, g, b, _ in nocturne_cmap(positions)
    ]


def apply_style() -> None:
    """
    Apply the nocturne palette as the global matplotlib style.

    Sets the color cycle, default colormap, and axes/figure colors for
    a dark-background look consistent with the palette.
    """
    plt.rcParams.update({
        "axes.prop_cycle":   cycler(color=categorical),
        "image.cmap":        "nocturne",
        "figure.facecolor":  VOID,
        "axes.facecolor":    VOID,
        "axes.edgecolor":    SHADOW,
        "axes.labelcolor":   FROST,
        "text.color":        FROST,
        "xtick.color":       PALE,
        "ytick.color":       PALE,
        "grid.color":        SHADOW,
        "grid.linestyle":    "--",
        "grid.alpha":        0.4,
        "legend.facecolor":  SHADOW,
        "legend.edgecolor":  PLUM,
        "legend.labelcolor": FROST,
    })


def apply_light_style() -> None:
    """
    Apply the nocturne palette with a white background.

    Keeps the categorical colour cycle and colormaps from the nocturne
    palette while using a white/light-grey background for readability in
    reports and notebooks.
    """
    plt.rcParams.update({
        "axes.prop_cycle":   cycler(color=categorical),
        "image.cmap":        "nocturne_light",
        "figure.facecolor":  "white",
        "axes.facecolor":    "#F8F8F8",
        "axes.edgecolor":    "#AAAAAA",
        "axes.labelcolor":   VOID,
        "text.color":        VOID,
        "xtick.color":       SHADOW,
        "ytick.color":       SHADOW,
        "grid.color":        "#DDDDDD",
        "grid.linestyle":    "--",
        "grid.alpha":        0.6,
        "legend.facecolor":  "white",
        "legend.edgecolor":  "#CCCCCC",
        "legend.labelcolor": VOID,
    })

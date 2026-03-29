import matplotlib as mpl

# Journal-specific width presets in inches.
JOURNAL_PRESETS = {
    "ieee": {
        # IEEE Author Center guidance for journal graphics:
        # one column = 3.5 in, two columns = 7.16 in
        "widths": {
            "single": 3.5,
            "medium": 5.4,   # practical in-between width, not an official IEEE width
            "double": 7.16,
        },
        "font_size": 8,
        "tick_size": 7,
        "legend_size": 7,
        "line_width": 1.2,
        "marker_size": 4,
        "default_ratio": 0.62,
    },

    "aps": {
        # APS style guidance:
        # single column ~ 8.5-8.6 cm (~3.35-3.4 in)
        # 1.5-column and 2-column figures are also acceptable when needed
        "widths": {
            "single": 3.38,
            "medium": 5.2,
            "double": 6.9,
        },
        "font_size": 8,
        "tick_size": 7,
        "legend_size": 7,
        "line_width": 1.15,
        "marker_size": 4,
        "default_ratio": 0.62,
    },

    "optica": {
        # Optica does not push as hard on fixed manuscript figure widths in the
        # author-facing guidance; this is a practical preset for optics papers.
        # Small figures <= 2.6 in may be placed side-by-side according to the style guide.
        "widths": {
            "single": 3.25,
            "medium": 5.0,
            "double": 6.75,
            "small_side_by_side": 2.6,
        },
        "font_size": 8,
        "tick_size": 7,
        "legend_size": 7,
        "line_width": 1.2,
        "marker_size": 4,
        "default_ratio": 0.65,
    },
}

def _base_rcparams():
    """
    Base publication-style Matplotlib settings.

    These are deliberately conservative:
    - serif fonts to blend with journal manuscripts
    - STIX math to resemble LaTeX math without requiring usetex
    - no top/right spines for a cleaner scientific plotting style
    - tight save settings to avoid extra whitespace in manuscripts
    """
    return {
        # Interactive display resolution.
        "figure.dpi": 150,

        # Saved raster resolution.
        "savefig.dpi": 300,

        # Use serif fonts to better match manuscript typography.
        "font.family": "serif",

        # STIX gives LaTeX-like math without full TeX rendering overhead.
        "mathtext.fontset": "stix",

        # Cleaner axis look for most scientific figures.
        "axes.spines.top": False,
        "axes.spines.right": False,

        # Keep ticks compact and readable.
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.major.pad": 2,
        "ytick.major.pad": 2,

        # Make interactive previews reserve space for labels/titles.
        # This helps plt.show() look much closer to the saved result.
        "figure.constrained_layout.use": True,

        # Tight export helps figures drop into papers cleanly.
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.02,
    }

def _journal_rcparams(preset):
    """
    Convert one journal preset entry into rcParams.
    """
    return {
        "font.size": preset["font_size"],
        "axes.labelsize": preset["font_size"],
        "axes.titlesize": preset["font_size"],
        "legend.fontsize": preset["legend_size"],
        "xtick.labelsize": preset["tick_size"],
        "ytick.labelsize": preset["tick_size"],
        "lines.linewidth": preset["line_width"],
        "lines.markersize": preset["marker_size"],
    }

def use_preset(journal="ieee"):
    """
    Apply a publication preset to Matplotlib.

    Parameters
    ----------
    journal : {"ieee", "aps", "optica"}
        Journal family whose defaults should be applied.
    """
    journal = journal.lower()
    if journal not in JOURNAL_PRESETS:
        valid = ", ".join(JOURNAL_PRESETS)
        raise ValueError(f"Unknown journal preset '{journal}'. Valid options: {valid}")

    rc = _base_rcparams()
    rc.update(_journal_rcparams(JOURNAL_PRESETS[journal]))
    mpl.rcParams.update(rc)
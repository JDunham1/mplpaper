from .styles import JOURNAL_PRESETS

def get_width(journal="ieee", kind="single"):
    """
    Return a target figure width in inches for a given journal preset.

    Parameters
    ----------
    journal : {"ieee", "aps", "optica"}
        Journal family.
    kind : str
        Width key, usually "single", "medium", or "double".
    """
    journal = journal.lower()
    try:
        return JOURNAL_PRESETS[journal]["widths"][kind]
    except KeyError as exc:
        valid_journals = ", ".join(JOURNAL_PRESETS)
        raise ValueError(
            f"Unknown journal '{journal}' or width kind '{kind}'. "
            f"Valid journals: {valid_journals}"
        ) from exc
    
def set_size(
    journal="ieee",
    width="single",
    fraction=1.0,
    ratio=None,
    subplots=(1, 1),
):
    """
    Compute a figure size in inches for final manuscript placement.

    The height formula is built so each subplot roughly preserves the
    same aspect ratio:
        fig_height = fig_width * ratio * (nrows / ncols)

    Parameters
    ----------
    journal : {"ieee", "aps", "optica"}
        Journal family preset.
    width : str or float
        Width key like "single"/"double", or a raw width in inches.
    fraction : float
        Fraction of the chosen width to occupy.
    ratio : float or None
        Target height/width ratio for a single subplot.
        If None, uses the journal preset default.
    subplots : tuple[int, int]
        (nrows, ncols) subplot arrangement.
    """
    preset = JOURNAL_PRESETS[journal.lower()]

    if isinstance(width, str):
        fig_width = preset["widths"][width] * fraction
    else:
        fig_width = float(width) * fraction

    if ratio is None:
        ratio = preset["default_ratio"]

    nrows, ncols = subplots
    fig_height = fig_width * ratio * (nrows / ncols)

    return (fig_width, fig_height)
from itertools import product

def _flatten_axes(axs):
    """
    Return a flat list of axes from a single Axes object or an array-like of Axes.

    Works with:
    - Single Axes
    - list/tuple of Axes
    - numpy arrays of Axes
    """
    if hasattr(axs, "text") and hasattr(axs, "transAxes"):
        return [axs]
    
    flat = []

    def _walk(obj):
        if hasattr(obj,"text") and hasattr(obj, "transAxes"):
            flat.append(obj)
        else:
            try:
                for item in obj:
                    _walk(item)
            except TypeError:
                raise TypeError("Could not interpret axs as an Axes object of riterable of Axes.")
    
    _walk(axs)
    return flat

def _get_axes_bbox(ax, fig=None, include_decorations=True):
    """
    Return an axis bounding box in figure coordinates.

    Parameters
    ----------
    ax : matplotlib Axis
        Axis whose bounding box is requested.
    fig : matplotlib Figure or None
        Figure containing the axes. If None, inferred from ax.figure
    include_decorations : bool
        If True, include tick labels, axis labels, and titles using
        the tight bounding box. If False, use only the raw axes box.
    
    Returns
    -------
    matplotlib.transforms.Bbox
        Bounding box in figure coordinates.
    """
    if fig is None:
        fig  = ax.figure
    
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()

    if include_decorations:
        bbox = ax.get_tightbbox(renderer)
        return bbox.transformed(fig.transFigure.inverted())
    else:
        return ax.get_position()

def _panel_strings(n, fmt="({})", start="a"):
    """
    Generate panel labels like (a), (b), (c), ...

    Parameters
    ----------
    n : int
        Number of labels needed.
    fmt : str
        Format string containing one replacement field, e.g. "({})" or "{}."
    start : str
        Starting lowercase letter.
    """
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    start_idx = alphabet.index(start.lower())

    labels = []
    for i in range(n):
        idx = start_idx + i
        if idx < len(alphabet):
            labels.append(fmt.format(alphabet[idx]))
        else:
            # After z, continue as aa, ab, ac, ...
            first = alphabet[(idx // len(alphabet)) - 1]
            second = alphabet[idx % len(alphabet)]
            labels.append(fmt.format(first + second))
    
    return labels

def add_axes_label(
        axes,
        label,
        loc="top center",
        xpad=0.0,
        ypad=0.0,
        fontsize=None,
        fontweight="bold",
        rotation=None,
        fig=None,
        **text_kwargs
):
    """
    Add a label relative to the bounding box of an arbitrary group of axes.

    Parameters
    ----------
    axes : matplotlib Axes or iterable of Axes
        One or more axes defining the group to label
    label : str
        Text to place for the group
    loc : {
        "top left", "top center", "top right",
        "bottom left", "bottom center", "bottom right",
        "left top", "left center", "left bottom",
        "right top", "right center", "right bottom"
    }
        Location on the outside edge of the group's bounding box.
    xpad : float
        Horizontal padding in figure coordinates
    ypad : float
        Vertical padding in figure coordinates
    fontsize : float or None
        Text font size. If None, Matplotlib default is used.
    fontweight : str
        Usually "bold" for publication-style axes labels
    rotation : float or None
        Text rotation in degrees. If None, a sensible default is chosen
        for left/right labels (90 deg) and top/bottom labels (0 deg).
    fig : matplotlib Figure or None
        Figure to place text into. If None, inferred from the first axis.
    **text_kwargs
        Additional keyword arguments passed to fig.text()

    Returns
    -------
    matplotlib.text.Text
        The created text artist.
    
    Notes
    -----
    The label is positioned in figure coordinates using the union of the axes positions.
    This makes it suitable for labeling arbitrary groups such as a full row, a full column,
    or an uneven subset of panels.
    """
    axes_list = _flatten_axes(axes)
    if len(axes_list) == 0:
        raise ValueError("No axes were provided to add_axes_label().")
    
    if fig is None:
        fig = axes_list[0].figure
    
    # Compute the union bounding box of all axes in figure coordinates.
    boxes = [
        _get_axes_bbox(ax, fig=fig, include_decorations=True) # grab axes bboxs including titles and labels.
        for ax in axes_list
    ]
    x0 = min(box.x0 for box in boxes)
    x1 = max(box.x1 for box in boxes)
    y0 = min(box.y0 for box in boxes)
    y1 = max(box.y1 for box in boxes)

    xc = 0.5 * (x0 + x1)
    yc = 0.5 * (y0 + y1)

    loc_map = {
        "top left":      (x0, y1, "left",   "bottom", 0),
        "top center":    (xc, y1, "center", "bottom", 0),
        "top right":     (x1, y1, "right",  "bottom", 0),

        "bottom left":   (x0, y0, "left",   "top",    0),
        "bottom center": (xc, y0, "center", "top",    0),
        "bottom right":  (x1, y0, "right",  "top",    0),

        "left top":      (x0, y1, "right",  "top",    90),
        "left center":   (x0, yc, "right",  "center", 90),
        "left bottom":   (x0, y0, "right",  "bottom", 90),

        "right top":     (x1, y1, "left",   "top",    90),
        "right center":  (x1, yc, "left",   "center", 90),
        "right bottom":  (x1, y0, "left",   "bottom", 90),
    }
    
    if loc not in loc_map:
        valid = ", ".join(loc_map)
        raise ValueError(f"Invalid loc='{loc}'. Valid options: {valid}.")
    
    x, y, ha, va, default_rotation = loc_map[loc]
    x += xpad
    y += ypad

    if rotation is None:
        rotation = default_rotation

    return fig.text(
        x,
        y,
        label,
        transform=fig.transFigure,
        ha=ha,
        va=va,
        fontsize=fontsize,
        fontweight=fontweight,
        rotation=rotation,
        **text_kwargs
    )

def add_panel_labels(
        axs,
        labels = None,
        fmt = "({})",
        start = "a",
        loc = "top left",
        xpad = 0.0,
        ypad = 0.0,
        fontsize = None,
        fontweight = "bold",
        **text_kwargs,
):
    """
    Adds a panel label to each axis in axs.

    Parameters
    ----------
    axs : matplotlib Axes or iterable of Axes
        Axis or collection of axes to label.
    labels : list[str] or None
        Explicit labels to use. If None, generates labels like (a), (b), ...
    fmt : str
        Format string used when auto-generating labels.
    start : str
        Starting letter for auto-generated labels.
    loc : {"top left", "top right", "bottom left", "bottom right"}
        Anchor corner for label placement
    xpad, ypad : float
        Extra offsets in axes coordinates.
    fontsize : float or None
        Label font size. If None, Matplotlib default is used.
    fontweight : str
        Usually "bold" for panel labels.
    **text_kwargs
        Extra keyword arguements passed to ax.text()
    """
    axes = _flatten_axes(axs)

    if labels is None:
        labels = _panel_strings(len(axes), fmt=fmt, start=start)
    
    if len(labels) != len(axes):
        raise ValueError(
            f"Number of labels ({len(labels)}) does not match "
            f"number of axes ({len(axes)})."
        )
    
    artists = []
    for ax,label in zip(axes, labels):
        txt = add_axes_label(
            [ax],
            label,
            loc=loc,
            xpad=xpad,
            ypad=ypad,
            fontsize=fontsize,
            fontweight=fontweight,
            rotation=0,
            **text_kwargs
        )
    
    return artists
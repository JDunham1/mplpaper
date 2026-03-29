Lightweight utilities for creating **publication-ready Matplotlib figures** with consistent sizing, styling, and labeling.

## Why?

Producing figures for papers often requires:

- manually tuning figure sizes for journal formats
- inconsistent font and rcParams
- tedious subplot labeling `(a), (b), ... `
- ad hoc placement of group/row labels

**Mplpaper** provides a minimal, composable toolkit to solve these problems:

- Journal-aware sizing (IEEE, Optica, APS)
- Consistent style presets via `rcParams`
- Automatic panel labeling
- Flexible group labeling for rows, columns, or arbitrary axes

## Example Output

A publication-ready figure with consisten sizing, styling, and labeling:
![Example figure](examples/output/IEEE_labels.png)

---

## Installation 

Clone the respository and install:
```bash
git clone https://github.com/JDunham1/mplpaper.git
cd mplpaper
pip install .
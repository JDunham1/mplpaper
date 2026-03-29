# This example script demonstrates the use of add_panel_labels in mplpaper.labels
# panel labels are anchored to a select bounding box corner with the loc argument
# the default label format is (a), (b), (c),...
# this can be modified by selecting a different starting letter (start)
# or by selecting a different format string (fmt)

import matplotlib.pyplot as plt
from mplpaper import use_preset, set_size, add_panel_labels

# Apply journal style
use_preset("ieee")

#  Simple data for example
x = list(range(11))
y = [xi**2 for xi in x]

# Create figure sized for double-column IEEE
fig, axs = plt.subplots(nrows=2,ncols=2,figsize=set_size("ieee", "double"))

for ax in axs.flatten():
    ax.plot(x, y, marker='o', label=r"$x^2$")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend()

add_panel_labels(axs,loc="top left")

fig.savefig("./examples/output/panel_labels.pdf")
plt.show()

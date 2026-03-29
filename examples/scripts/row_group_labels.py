# This example script demonstrates the use of the add_axes_labels primitive in mplpaper.labels
# axes labels are anchored to a select bounding box corner with the loc argument
# The bounding box used is a union of the individual bounding boxes of all axes provided in axes

import matplotlib.pyplot as plt
from mplpaper import use_preset, set_size, add_axes_label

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

#accepted locs are left, center, or right alignment of top, bottom, left, or right side of the bbox.
# left and right labels are rotated 90 degrees by default but this can be overwritten with rotation argument
xpad = 0; ypad = 1
add_axes_label(axs[0,:],label="Group 1",loc="left center",xpad=xpad,ypad=ypad)
add_axes_label(axs[1,:],label="Group 2",loc="left center",xpad=xpad,ypad=ypad)

fig.savefig("./examples/output/row_group_labels.pdf")
plt.show()

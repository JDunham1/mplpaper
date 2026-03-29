import matplotlib.pyplot as plt
from mplpaper import use_preset, set_size, add_panel_labels, add_axes_label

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

add_panel_labels(axs,loc= "top left")
xpad = -0.02; ypad = 0.04
add_axes_label(axs[0,:],label="Group 1",loc="left center",xpad=xpad,ypad=ypad)
add_axes_label(axs[1,:],label="Group 2",loc="left center",xpad=xpad,ypad=ypad)

fig.savefig("./examples/output/IEEE_labels.pdf")
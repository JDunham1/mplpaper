import matplotlib.pyplot as plt
from mplpaper import use_preset, set_size

# Apply journal style
use_preset("ieee")

#  Simple data for example
x = list(range(11))
y = [xi**2 for xi in x]

# Create figure sized for single-column IEEE
fig, ax = plt.subplots(figsize=set_size("ieee", "single"))

ax.plot(x, y, marker='o', label=r"$x^2$")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend()

fig.savefig("./examples/output/IEEE_single.pdf")
plt.show()

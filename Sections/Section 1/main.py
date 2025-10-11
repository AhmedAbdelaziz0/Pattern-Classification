import matplotlib.pyplot as plt

def draw_uniform_prob(x1, x2, prior, color, label):
    h = 1 / abs((x2 - x1))
    h = h * prior
    plt.plot((x1, x1, x1, x2, x2, x2), (h, 0, h, h, h, 0))
    plt.fill_between(
        [x1, x2],
        [0, 0],
        h,
        color=color,
        alpha=0.4,
        label=label,
    )


# Draw the distributions
draw_uniform_prob(-3, 2, 0.8, "skyblue", "Uniform(-3, 2)\nprior = 0.4")
draw_uniform_prob(-1, 1, 0.2, "lightgreen", "Uniform(-1, 1)\nprior = 0.6")

# Add title
plt.title("Mixture of Two Uniform Distributions")

# Add axis labels
plt.xlabel("x")
plt.ylabel("Probability Density")

# Add legend
plt.legend()

# Add some info as text annotation
plt.text(
    -2.5,
    0.15,
    "Mixture: 0.4 * U(-3,2) + 0.6 * U(-1,1)",
    bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.5),
    fontsize=10,
)

plt.show()

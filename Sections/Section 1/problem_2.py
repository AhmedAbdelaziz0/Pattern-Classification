import matplotlib.pyplot as plt
import numpy as np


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


def draw_piecewise(prior):
    x = np.linspace(0, 2, 1000)
    y = np.zeros_like(x)
    mask1 = x <= 0.5
    mask2 = x > 0.5
    y[mask1] = 2 * x[mask1]
    y[mask2] = -(2 / 3) * (x[mask2] - 2)
    y = y * prior

    # Plot the function in a single color
    plt.plot(
        x,
        y,
        "b-",
        linewidth=2,
    )

    # Add shading below the curve
    plt.fill_between(x, 0, y, color="b", alpha=0.3)


# Add axis labels
plt.xlabel("x")
plt.ylabel("Probability Density")

# Add legend
plt.legend()
# Call the function to draw
draw_piecewise(0.75)
draw_uniform_prob(1.5, 3, 0.25, "skyblue", "Uniform(-3, 2)\nprior = 0.4")
plt.show()

import numpy as np
import matplotlib.pyplot as plt
import math
from pathlib import Path

# ============================================================
#              BISECTION METHOD - NUMERICAL METHODS
# ============================================================

# Q1: x^3 - x^2 + x - 7 = 0
def f1(x):
    return x**3 - x**2 + x - 7

# Q2: x^3 - 2x - 5 = 0
def f2(x):
    return x**3 - 2*x - 5

# Q3: x^3 - 4x - 9 = 0
def f3(x):
    return x**3 - 4*x - 9

# Q4: x - cos(x) = 0
def f4(x):
    return x - math.cos(x)

# Q5: 3x - e^x = 0
def f5(x):
    return 3*x - math.exp(x)


# ============================================================
#                  BISECTION METHOD FUNCTION
# ============================================================

def bisection(f, a, b, max_iterations=9):

    # Check whether the interval contains a root
    if f(a) * f(b) >= 0:
        raise ValueError("Invalid interval!")

    print("\nIteration Table")
    print("-" * 75)
    print(f"{'n':<8}{'a':<12}{'b':<12}{'Midpoint':<15}{'f(Midpoint)':<15}")
    print("-" * 75)

    for i in range(1, max_iterations + 1):

        # Calculate midpoint
        c = (a + b) / 2

        # Calculate function value at midpoint
        fc = f(c)

        # Display iteration values
        print(f"{i:<8}{a:<12.6f}{b:<12.6f}{c:<15.6f}{fc:<15.6f}")

        # Check whether the midpoint is the root
        if fc == 0:
            break

        # Select the interval containing the root
        if f(a) * fc < 0:
            b = c
        else:
            a = c

    return c


# ============================================================
#                    EXERCISE QUESTIONS
# ============================================================

questions = [
    ("Q1: x³ - x² + x - 7", f1, 2, 3),
    ("Q2: x³ - 2x - 5", f2, 2, 3),
    ("Q3: x³ - 4x - 9", f3, 2, 3),
    ("Q4: x - cos(x)", f4, 0, 1),
    ("Q5: 3x - eˣ", f5, 0, 1)
]


# ============================================================
#                SOLVE ALL FIVE QUESTIONS
# ============================================================

roots = []

for title, f, a, b in questions:

    print("\n\n" + "=" * 75)
    print(title)
    print(f"Initial Interval: [{a}, {b}]")
    print("=" * 75)

    root = bisection(f, a, b, max_iterations=9)

    roots.append(root)

    print("\nApproximate Root =", round(root, 6))


# ============================================================
#                       GRAPH PLOTTING
# ============================================================

fig, axes = plt.subplots(2, 3, figsize=(15, 9))

axes = axes.flatten()

for i, (title, f, a, b) in enumerate(questions):

    # Generate x values around the given interval
    x = np.linspace(a - 0.5, b + 0.5, 400)

    # Calculate corresponding y values
    y = [f(value) for value in x]

    # Plot the function
    axes[i].plot(x, y, label="f(x)", linewidth=2)

    # Draw x and y axes
    axes[i].axhline(0, color="black", linewidth=0.8)
    axes[i].axvline(0, color="black", linewidth=0.8)

    # Mark the approximate root
    axes[i].scatter(
        roots[i],
        f(roots[i]),
        color="red",
        label=f"Root = {roots[i]:.4f}",
        zorder=5
    )

    # Mark initial interval
    axes[i].axvline(a, linestyle="--", alpha=0.5)
    axes[i].axvline(b, linestyle="--", alpha=0.5)

    # Graph formatting
    axes[i].set_title(title)
    axes[i].set_xlabel("x")
    axes[i].set_ylabel("f(x)")
    axes[i].grid(True, alpha=0.3)
    axes[i].legend()


# Remove unused sixth graph
fig.delaxes(axes[5])

# Main heading
fig.suptitle(
    "Bisection Method - Exercise 10.1",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()
plot_path = Path(__file__).resolve().with_name("bisection_method_plot.png")
fig.savefig(plot_path, dpi=300, bbox_inches="tight")
print(f"\nGraph saved to: {plot_path}")
plt.show()

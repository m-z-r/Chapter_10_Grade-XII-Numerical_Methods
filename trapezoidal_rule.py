
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================================
# FBISE GRADE 12 - NUMERICAL METHODS
# UNIT 10: NUMERICAL METHODS
# EXERCISE 10.2
# METHOD: TRAPEZOIDAL RULE
# QUESTIONS: 1-6
# ==========================================================

# Formula:
#
# I = (h/2) [y0 + yn + 2(y1 + y2 + ... + yn-1)]
#
# h = (b-a)/n
#
# ==========================================================


def trapezoidal_rule(x, y, question, ax, function=None):

    n = len(x) - 1
    h = x[1] - x[0]

    print("\n")
    print("=" * 75)
    print(f"EXERCISE 10.2 - {question}")
    print("METHOD: TRAPEZOIDAL RULE")
    print("=" * 75)

    print(f"Number of subintervals (n) = {n}")
    print(f"Step size (h) = {h:.6f}")

    # ------------------------------------------------------
    # DISPLAY THE TABLE OF ORDINATES
    # ------------------------------------------------------

    print("\nTABLE OF ORDINATES")
    print("-" * 75)
    print(f"{'i':<8}{'x':<15}{'f(x)':<15}")
    print("-" * 75)

    for i in range(n + 1):
        print(f"{i:<8}{x[i]:<15.6f}{y[i]:<15.6f}")

    print("-" * 75)

    # ------------------------------------------------------
    # CALCULATE END AND MIDDLE ORDINATES
    # ------------------------------------------------------

    end_sum = y[0] + y[n]
    middle_sum = np.sum(y[1:n])

    print("\nSUM OF ORDINATES")

    print(f"End ordinates:")
    print(f"y0 + y{n} = {y[0]:.6f} + {y[n]:.6f}")
    print(f"          = {end_sum:.6f}")

    print("\nMiddle ordinates:")

    for i in range(1, n):
        print(f"y{i} = {y[i]:.6f}")

    print(f"Sum of middle ordinates = {middle_sum:.6f}")

    # ------------------------------------------------------
    # CALCULATE INDIVIDUAL TRAPEZOID AREAS
    # ------------------------------------------------------

    print("\nINDIVIDUAL TRAPEZOID AREAS")
    print("-" * 75)

    total_area = 0

    for i in range(n):

        area = (h / 2) * (y[i] + y[i + 1])

        total_area += area

        print(
            f"Trapezoid {i + 1}: "
            f"(h/2) [{y[i]:.6f} + {y[i + 1]:.6f}] "
            f"= {area:.6f}"
        )

    # ------------------------------------------------------
    # APPLY THE TRAPEZOIDAL RULE
    # ------------------------------------------------------

    print("\nFINAL CALCULATION")
    print("-" * 75)

    print("Formula:")
    print("I = (h/2) [y0 + yn + 2(middle ordinates)]")

    print("\nSubstitution:")

    print(
        f"I = ({h:.6f}/2) "
        f"[{end_sum:.6f} + 2({middle_sum:.6f})]"
    )

    integral = (h / 2) * (
        end_sum + 2 * middle_sum
    )

    print(f"\nApproximate Integral = {integral:.6f}")

    print("=" * 75)

    # ------------------------------------------------------
    # GRAPH REPRESENTATION
    # ------------------------------------------------------

    if function is not None:

        x_smooth = np.linspace(x[0], x[-1], 400)
        y_smooth = function(x_smooth)

        ax.plot(
            x_smooth,
            y_smooth,
            label="f(x)",
            linewidth=2
        )

    else:

        ax.plot(
            x,
            y,
            label="Given data",
            linewidth=2
        )

    # Plot the ordinates
    ax.plot(
        x,
        y,
        "o",
        label="Ordinates"
    )

    # Draw trapezoidal regions
    ax.fill_between(
        x,
        y,
        alpha=0.2
    )

    ax.set_title(
        f"Exercise 10.2 - {question}",
        fontsize=10
    )

    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")

    ax.grid(True)
    ax.legend(fontsize=8)


# ==========================================================
# QUESTION 1
#
# Given tabulated values
# Interval: [0, 4]
# Number of subintervals: 8
# ==========================================================

x1 = np.arange(0, 4.5, 0.5)

y1 = np.array([
    1, 1.649, 2.718, 4.482, 7.389,
    12.18, 20.09, 22.12, 45.60
])


# ==========================================================
# QUESTION 2
#
# Given tabulated values
# Interval: [-1, 7]
# Number of subintervals: 8
# ==========================================================

x2 = np.arange(-1, 8, 1)

y2 = np.array([
    0.9848, 1, 0.9848, 0.9397, 0.8660,
    0.7660, 0.6428, 0.500, 0.3420
])


# ==========================================================
# QUESTION 3
#
# f(x) = 1/(2+x^2)
# Interval: [0, 1]
# Number of subintervals: 8
# ==========================================================

f3 = lambda x: 1 / (2 + x**2)

x3 = np.linspace(0, 1, 9)
y3 = f3(x3)


# ==========================================================
# QUESTION 4
#
# f(x) = 1/(1+x)
# Interval: [0, 1]
# Number of subintervals: 8
# ==========================================================

f4 = lambda x: 1 / (1 + x)

x4 = np.linspace(0, 1, 9)
y4 = f4(x4)


# ==========================================================
# QUESTION 5
#
# f(x) = sin(x)
# Interval: [0, pi/2]
# Number of subintervals: 6
# Angles are in radians
# ==========================================================

f5 = lambda x: np.sin(x)

x5 = np.linspace(0, np.pi / 2, 7)
y5 = f5(x5)


# ==========================================================
# QUESTION 6
#
# f(x) = x^2/(1+x)
# Interval: [0, 3]
# Number of subintervals: 10
# ==========================================================

f6 = lambda x: x**2 / (1 + x)

x6 = np.linspace(0, 3, 11)
y6 = f6(x6)


# ==========================================================
# RUN ALL QUESTIONS
# EXERCISE 10.2 - TRAPEZOIDAL RULE
# ==========================================================

fig, axes = plt.subplots(
    2, 3,
    figsize=(16, 9)
)

axes = axes.flatten()

trapezoidal_rule(
    x1, y1, "Question 1", axes[0]
)

trapezoidal_rule(
    x2, y2, "Question 2", axes[1]
)

trapezoidal_rule(
    x3, y3, "Question 3", axes[2], f3
)

trapezoidal_rule(
    x4, y4, "Question 4", axes[3], f4
)

trapezoidal_rule(
    x5, y5, "Question 5", axes[4], f5
)

trapezoidal_rule(
    x6, y6, "Question 6", axes[5], f6
)


# ==========================================================
# FINAL GRAPH WINDOW
# ==========================================================

plt.suptitle(
    "Exercise 10.2 - Trapezoidal Rule (Questions 1-6)",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()
plot_path = Path(__file__).resolve().with_name("trapezoidal_rule_plot.png")
fig.savefig(plot_path, dpi=300, bbox_inches="tight")
print(f"\nGraph saved to: {plot_path}")
plt.show()

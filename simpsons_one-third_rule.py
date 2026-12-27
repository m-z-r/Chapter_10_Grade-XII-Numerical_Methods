
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================================
# FBISE GRADE 12 - NUMERICAL METHODS
# UNIT 10: NUMERICAL METHODS
# EXERCISE 10.2
# METHOD: SIMPSON'S 1/3 RULE
# QUESTIONS: 1-6
# ==========================================================

# Formula:
#
# I = (h/3) [y0 + yn + 4(odd ordinates)
#                         + 2(even ordinates)]
#
# h = (b-a)/n
#
# IMPORTANT:
# Simpson's 1/3 Rule requires an EVEN number
# of subintervals.
#
# ==========================================================


def simpsons_rule(x, y, question, ax, function=None):

    n = len(x) - 1
    h = x[1] - x[0]

    if n % 2 != 0:
        raise ValueError(
            "Simpson's 1/3 Rule requires an even number of subintervals."
        )

    print("\n")
    print("=" * 75)
    print(f"EXERCISE 10.2 - {question}")
    print("METHOD: SIMPSON'S 1/3 RULE")
    print("=" * 75)

    print(f"Number of subintervals (n) = {n}")
    print(f"Step size (h) = {h:.6f}")

    # ------------------------------------------------------
    # DISPLAY THE TABLE OF ORDINATES
    # ------------------------------------------------------

    print("\nTABLE OF ORDINATES")
    print("-" * 75)
    print(
        f"{'i':<8}{'x':<15}{'f(x)':<15}"
        f"{'Coefficient':<15}{'Weighted Value':<15}"
    )
    print("-" * 75)

    for i in range(n + 1):

        # Assign Simpson's coefficients
        if i == 0 or i == n:
            coefficient = 1

        elif i % 2 == 1:
            coefficient = 4

        else:
            coefficient = 2

        weighted_value = coefficient * y[i]

        print(
            f"{i:<8}{x[i]:<15.6f}{y[i]:<15.6f}"
            f"{coefficient:<15}{weighted_value:<15.6f}"
        )

    print("-" * 75)

    # ------------------------------------------------------
    # CALCULATE END, ODD AND EVEN ORDINATES
    # ------------------------------------------------------

    end_sum = y[0] + y[n]

    odd_sum = np.sum(y[1:n:2])

    even_sum = np.sum(y[2:n:2])

    print("\nSUM OF ORDINATES")

    print("\nEnd ordinates:")
    print(f"y0 + y{n} = {y[0]:.6f} + {y[n]:.6f}")
    print(f"          = {end_sum:.6f}")

    print("\nOdd ordinates:")

    for i in range(1, n, 2):
        print(f"y{i} = {y[i]:.6f}")

    print(f"Sum of odd ordinates = {odd_sum:.6f}")

    print("\nEven ordinates:")

    for i in range(2, n, 2):
        print(f"y{i} = {y[i]:.6f}")

    print(f"Sum of even ordinates = {even_sum:.6f}")

    # ------------------------------------------------------
    # APPLY SIMPSON'S 1/3 RULE
    # ------------------------------------------------------

    print("\nFINAL CALCULATION")
    print("-" * 75)

    print("Formula:")
    print("I = (h/3) [y0 + yn + 4(odd) + 2(even)]")

    print("\nSubstitution:")

    print(
        f"I = ({h:.6f}/3) "
        f"[{end_sum:.6f} + 4({odd_sum:.6f}) "
        f"+ 2({even_sum:.6f})]"
    )

    integral = (h / 3) * (
        end_sum + 4 * odd_sum + 2 * even_sum
    )

    print(f"\nApproximate Integral = {integral:.6f}")

    # ------------------------------------------------------
    # CALCULATE INDIVIDUAL SIMPSON PANELS
    # ------------------------------------------------------

    print("\nINDIVIDUAL SIMPSON PANELS")
    print("-" * 75)

    total_panel_area = 0

    for i in range(0, n, 2):

        panel_area = (h / 3) * (
            y[i] + 4 * y[i + 1] + y[i + 2]
        )

        total_panel_area += panel_area

        print(
            f"Panel {i//2 + 1}: "
            f"(h/3) [{y[i]:.6f} + "
            f"4({y[i+1]:.6f}) + {y[i+2]:.6f}] "
            f"= {panel_area:.6f}"
        )

    print("-" * 75)
    print(f"Sum of Simpson panels = {total_panel_area:.6f}")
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

    # Draw quadratic curves through groups of three points
    for i in range(0, n, 2):

        x_panel = x[i:i+3]
        y_panel = y[i:i+3]

        # Fit a quadratic polynomial through three ordinates
        coefficients = np.polyfit(
            x_panel,
            y_panel,
            2
        )

        x_curve = np.linspace(
            x_panel[0],
            x_panel[2],
            100
        )

        y_curve = np.polyval(
            coefficients,
            x_curve
        )

        ax.plot(
            x_curve,
            y_curve,
            linewidth=2
        )

        ax.fill_between(
            x_curve,
            y_curve,
            alpha=0.15
        )

    # Mark all given ordinates
    ax.plot(
        x,
        y,
        "o",
        label="Ordinates"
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
# EXERCISE 10.2 - SIMPSON'S 1/3 RULE
# ==========================================================

fig, axes = plt.subplots(
    2, 3,
    figsize=(16, 9)
)

axes = axes.flatten()

simpsons_rule(
    x1, y1, "Question 1", axes[0]
)

simpsons_rule(
    x2, y2, "Question 2", axes[1]
)

simpsons_rule(
    x3, y3, "Question 3", axes[2], f3
)

simpsons_rule(
    x4, y4, "Question 4", axes[3], f4
)

simpsons_rule(
    x5, y5, "Question 5", axes[4], f5
)

simpsons_rule(
    x6, y6, "Question 6", axes[5], f6
)


# ==========================================================
# FINAL GRAPH WINDOW
# ==========================================================

plt.suptitle(
    "Exercise 10.2 - Simpson's 1/3 Rule (Questions 1-6)",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()
plot_path = Path(__file__).resolve().with_name("simpsons_one-third_rule_plot.png")
fig.savefig(plot_path, dpi=300, bbox_inches="tight")
print(f"\nGraph saved to: {plot_path}")
plt.show()

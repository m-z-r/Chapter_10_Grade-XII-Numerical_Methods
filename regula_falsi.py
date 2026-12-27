
import numpy as np
import matplotlib.pyplot as plt
import math
from pathlib import Path

# ============================================================
#             REGULA FALSI METHOD - NUMERICAL METHODS
#                       EXERCISE 10.1
# ============================================================

# Q6: x^3 - 4x - 9 = 0
def f6(x):
    return x**3 - 4*x - 9


# Q7: x^3 - 4x - 1 = 0
def f7(x):
    return x**3 - 4*x - 1


# Q8: x * e^x - 2 = 0
def f8(x):
    return x * math.exp(x) - 2


# Q9: e^x * sin(x) - 1 = 0
def f9(x):
    return math.exp(x) * math.sin(x) - 1


# Q10: x - cos(x) = 0
def f10(x):
    return x - math.cos(x)


# ============================================================
#                  REGULA FALSI FUNCTION
# ============================================================

def regula_falsi(f, a, b, max_iterations=9):

    # Calculate function values at endpoints
    fa = f(a)
    fb = f(b)

    # Check whether the interval brackets a root
    if fa * fb > 0:
        raise ValueError("Invalid interval! No sign change.")

    root = None

    print("\nIteration Table")
    print("-" * 95)

    print(
        f"{'n':<5}{'a':<12}{'b':<12}"
        f"{'f(a)':<14}{'f(b)':<14}"
        f"{'x':<14}{'f(x)':<14}"
    )

    print("-" * 95)

    for i in range(1, max_iterations + 1):

        # Calculate the new approximation using
        # the Regula Falsi formula:
        #
        # x = (a*f(b) - b*f(a)) / (f(b) - f(a))

        x = (a * fb - b * fa) / (fb - fa)

        # Calculate function value at the new point
        fx = f(x)

        root = x

        # Display iteration values
        print(
            f"{i:<5}{a:<12.6f}{b:<12.6f}"
            f"{fa:<14.6f}{fb:<14.6f}"
            f"{x:<14.6f}{fx:<14.6f}"
        )

        # Stop if an exact root is found
        if fx == 0:
            break

        # Update the interval according to the sign change
        if fa * fx < 0:

            # Root lies between a and x
            b = x
            fb = fx

        else:

            # Root lies between x and b
            a = x
            fa = fx

    return root


# ============================================================
#                    EXERCISE QUESTIONS
# ============================================================

questions = [

    ("Q6: x³ - 4x - 9", f6, 2, 3),

    ("Q7: x³ - 4x - 1", f7, 2, 3),

    ("Q8: xeˣ - 2", f8, 0, 1),

    ("Q9: eˣ sin(x) - 1", f9, 0, 1),

    ("Q10: x - cos(x)", f10, 0, 1)

]


# ============================================================
#                SOLVE ALL FIVE QUESTIONS
# ============================================================

roots = []

for title, f, a, b in questions:

    print("\n\n" + "=" * 95)
    print(title)
    print(f"Initial Interval: [{a}, {b}]")
    print("=" * 95)

    root = regula_falsi(
        f,
        a,
        b,
        max_iterations=9
    )

    roots.append(root)

    print("\nApproximate Root =", round(root, 6))
    print("Root correct to two decimal places =", f"{root:.2f}")


# ============================================================
#                       GRAPH PLOTTING
# ============================================================

# Create a figure containing five separate graphs
fig, axes = plt.subplots(2, 3, figsize=(15, 9))

axes = axes.flatten()

for i, (title, f, a, b) in enumerate(questions):

    # Generate x values for plotting
    x_values = np.linspace(a - 0.5, b + 0.5, 400)

    # Calculate corresponding y values
    y_values = [f(x) for x in x_values]

    # Plot the function
    axes[i].plot(
        x_values,
        y_values,
        label="f(x)",
        linewidth=2
    )

    # Draw coordinate axes
    axes[i].axhline(0, color="black", linewidth=0.8)
    axes[i].axvline(0, color="black", linewidth=0.8)

    # Mark the approximate root
    axes[i].scatter(
        roots[i],
        f(roots[i]),
        color="red",
        s=50,
        label=f"Root = {roots[i]:.4f}",
        zorder=5
    )

    # Show initial interval boundaries
    axes[i].axvline(a, linestyle="--", alpha=0.5)
    axes[i].axvline(b, linestyle="--", alpha=0.5)

    # Graph labels and formatting
    axes[i].set_title(title)
    axes[i].set_xlabel("x")
    axes[i].set_ylabel("f(x)")
    axes[i].grid(True, alpha=0.3)
    axes[i].legend()


# Remove unused sixth graph
fig.delaxes(axes[5])

# Main title
fig.suptitle(
    "Regula Falsi Method - Exercise 10.1",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()

plot_path = Path(__file__).resolve().with_name("regula_falsi_plot.png")
fig.savefig(plot_path, dpi=300, bbox_inches="tight")
print(f"\nGraph saved to: {plot_path}")

# Display all five graphs
plt.show()

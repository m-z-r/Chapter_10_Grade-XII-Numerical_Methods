
import numpy as np
import matplotlib.pyplot as plt
import math
from pathlib import Path

# ============================================================
#          NEWTON-RAPHSON METHOD - NUMERICAL METHODS
#                      EXERCISE 10.1
# ============================================================

# Q11: x^3 - 3x - 5 = 0
def f11(x):
    return x**3 - 3*x - 5

def df11(x):
    return 3*x**2 - 3


# Q12: x^4 - x - 10 = 0
def f12(x):
    return x**4 - x - 10

def df12(x):
    return 4*x**3 - 1


# Q13: e^x = 1 + 2x
def f13(x):
    return math.exp(x) - 1 - 2*x

def df13(x):
    return math.exp(x) - 2


# Q14: 3x - 1 = cos(x)
def f14(x):
    return 3*x - 1 - math.cos(x)

def df14(x):
    return 3 + math.sin(x)


# Q15: sin(x) = 1 - x
def f15(x):
    return math.sin(x) + x - 1

def df15(x):
    return math.cos(x) + 1


# Q16: x^2 + 4sin(x) = 0
def f16(x):
    return x**2 + 4*math.sin(x)

def df16(x):
    return 2*x + 4*math.cos(x)


# ============================================================
#                 NEWTON-RAPHSON FUNCTION
# ============================================================

def newton_raphson(f, df, x0, max_iterations=20):

    # Store the initial guess
    x = x0

    print("\nIteration Table")
    print("-" * 85)

    derivative_header = "f'(x)"
    print(
        f"{'n':<6}{'x(n)':<15}"
        f"{'f(x)':<18}{derivative_header:<18}{'x(n+1)':<15}"
    )

    print("-" * 85)

    for n in range(max_iterations):

        # Calculate function value
        fx = f(x)

        # Calculate derivative value
        dfx = df(x)

        # Avoid division by zero
        if abs(dfx) < 1e-12:
            raise ZeroDivisionError(
                "Derivative is too close to zero!"
            )

        # Apply Newton-Raphson formula:
        # x(n+1) = x(n) - f(x(n))/f'(x(n))

        x_new = x - fx / dfx

        # Display iteration values
        print(
            f"{n:<6}{x:<15.6f}"
            f"{fx:<18.8f}{dfx:<18.8f}"
            f"{x_new:<15.6f}"
        )

        # Stop when consecutive approximations
        # agree to three decimal places
        if round(x_new, 3) == round(x, 3):
            x = x_new
            break

        # Update the approximation
        x = x_new

    return x


# ============================================================
#                   EXERCISE QUESTIONS
# ============================================================

questions = [

    ("Q11: x³ - 3x - 5", f11, df11),

    ("Q12: x⁴ - x - 10", f12, df12),

    ("Q13: eˣ - 1 - 2x", f13, df13),

    ("Q14: 3x - 1 - cos(x)", f14, df14),

    ("Q15: sin(x) + x - 1", f15, df15),

    ("Q16: x² + 4sin(x)", f16, df16)

]


# ============================================================
#                SOLVE ALL SIX QUESTIONS
# ============================================================

roots = []

for title, f, df in questions:

    print("\n\n" + "=" * 85)
    print(title)
    print("Initial Guess: x0 = 2")
    print("=" * 85)

    root = newton_raphson(
        f,
        df,
        x0=2,
        max_iterations=20
    )

    roots.append(root)

    print("\nApproximate Root =", round(root, 6))
    print("Root correct to 3 decimal places =", f"{root:.3f}")


# ============================================================
#                       GRAPH PLOTTING
# ============================================================

# Create six individual graphs in one window
fig, axes = plt.subplots(2, 3, figsize=(16, 10))

axes = axes.flatten()

for i, (title, f, df) in enumerate(questions):

    # Select a suitable graph range around
    # the initial guess and calculated root
    left = min(2, roots[i]) - 0.5
    right = max(2, roots[i]) + 0.5

    x_values = np.linspace(left, right, 500)

    # Calculate function values
    y_values = [f(x) for x in x_values]

    # Plot the function
    axes[i].plot(
        x_values,
        y_values,
        linewidth=2,
        label="f(x)"
    )

    # Draw coordinate axes
    axes[i].axhline(0, color="black", linewidth=0.8)
    axes[i].axvline(0, color="black", linewidth=0.8)

    # Mark the calculated root
    axes[i].scatter(
        roots[i],
        f(roots[i]),
        color="red",
        s=55,
        label=f"Root = {roots[i]:.3f}",
        zorder=5
    )

    # Mark the initial guess
    axes[i].scatter(
        2,
        f(2),
        color="green",
        s=40,
        label="Initial guess = 2",
        zorder=5
    )

    # Graph formatting
    axes[i].set_title(title)
    axes[i].set_xlabel("x")
    axes[i].set_ylabel("f(x)")
    axes[i].grid(True, alpha=0.3)
    axes[i].legend(fontsize=8)


# Main heading
fig.suptitle(
    "Newton-Raphson Method - Exercise 10.1",
    fontsize=17,
    fontweight="bold"
)

plt.tight_layout()

plot_path = Path(__file__).resolve().with_name("newton_raphson_method_fixed_plot.png")
fig.savefig(plot_path, dpi=300, bbox_inches="tight")
print(f"\nGraph saved to: {plot_path}")

# Display all six graphs
plt.show()

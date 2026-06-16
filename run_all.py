"""Regenerate iteration 1 results and figures.

Run from the project root using:
    python run_all.py
"""

from __future__ import annotations

import math
from pathlib import Path

from convergence import compute_errors, estimate_loglog_slope
from integrate import midpoint, trapezoidal
from plotting import plot_iteration1_convergence


def main() -> None:
    n_values = [10, 20, 40, 80, 160, 320]
    f = math.sin
    a = 0.0
    b = math.pi
    exact = 2.0

    results = {
        "midpoint": compute_errors(midpoint, f, a, b, exact, n_values),
        "trapezoidal": compute_errors(trapezoidal, f, a, b, exact, n_values),
    }

    figure_path = Path("figures") / "iteration1_convergence.png"
    plot_iteration1_convergence(results, figure_path)

    print("Iteration 1 convergence slopes:")
    for method_name, data in results.items():
        slope = estimate_loglog_slope(data["n"], data["error"])
        print(f"  {method_name:12s}: slope = {slope:.3f}")
    print(f"Saved figure: {figure_path}")


if __name__ == "__main__":
    main()

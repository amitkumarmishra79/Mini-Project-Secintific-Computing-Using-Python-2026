"""Plotting utilities for the numerical integration mini-project."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt


def plot_iteration1_convergence(results: dict, output_path: str | Path) -> None:
    """Create a log-log convergence plot for iteration 1."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.figure()
    for method_name, data in results.items():
        plt.loglog(data["n"], data["error"], marker="o", label=method_name)
    plt.xlabel("Number of subintervals, n")
    plt.ylabel("Absolute error")
    plt.title("Iteration 1 convergence: integral of sin(x) over [0, pi]")
    plt.legend()
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()

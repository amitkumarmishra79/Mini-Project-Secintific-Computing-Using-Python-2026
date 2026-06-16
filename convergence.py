"""Convergence utilities for the numerical integration mini-project."""

from __future__ import annotations

from typing import Callable, Iterable

import numpy as np


def compute_errors(method: Callable, f: Callable, a: float, b: float,
                   exact: float, n_values: Iterable[int]) -> dict:
    """Compute absolute errors for a quadrature method over several n values."""
    n_array = np.asarray(list(n_values), dtype=int)
    approximations = np.array([method(f, a, b, int(n)) for n in n_array], dtype=float)
    errors = np.abs(approximations - exact)
    return {
        "n": n_array,
        "approximation": approximations,
        "error": errors,
    }


def estimate_loglog_slope(n_values, errors) -> float:
    """Estimate convergence slope from log(error) versus log(n).

    Zero errors are ignored because log(0) is undefined.
    """
    n = np.asarray(n_values, dtype=float)
    e = np.asarray(errors, dtype=float)
    mask = e > 0
    if mask.sum() < 2:
        raise ValueError("At least two positive errors are required to estimate slope")
    slope, _ = np.polyfit(np.log(n[mask]), np.log(e[mask]), 1)
    return float(slope)

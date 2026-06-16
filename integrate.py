"""Numerical integration methods for fixed-step quadrature.

Iteration 1 implements:
- midpoint rule
- trapezoidal rule (loop-based)

The functions accept any callable ``f(x)`` and integrate over a finite
interval [a, b] using n equal subintervals.
"""

from __future__ import annotations

from typing import Callable


def _validate_interval_count(n: int) -> None:
    """Validate that the number of subintervals is a positive integer."""
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n <= 0:
        raise ValueError("n must be a positive integer")


def midpoint(f: Callable[[float], float], a: float, b: float, n: int) -> float:
    """Approximate the definite integral of f from a to b using midpoint rule.

    Parameters
    ----------
    f:
        Callable function of one variable.
    a, b:
        Integration limits.
    n:
        Number of equal subintervals. Must be a positive integer.

    Returns
    -------
    float
        Numerical approximation of the integral.
    """
    _validate_interval_count(n)

    if a == b:
        return 0.0

    h = (b - a) / n
    total = 0.0
    for i in range(n):
        x_mid = a + (i + 0.5) * h
        total += f(x_mid)
    return h * total


def trapezoidal(f: Callable[[float], float], a: float, b: float, n: int) -> float:
    """Approximate the definite integral of f from a to b using trapezoidal rule.

    This is the transparent loop-based implementation retained for testing
    and later benchmarking against a vectorised implementation.
    """
    _validate_interval_count(n)

    if a == b:
        return 0.0

    h = (b - a) / n
    total = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        total += f(a + i * h)
    return h * total

"""Pytest tests for iteration 1 numerical integration methods."""

from __future__ import annotations

import math

import pytest

from integrate import midpoint, trapezoidal


TEST_CASES = [
    (lambda x: x**2, 0.0, 1.0, 1.0 / 3.0),
    (math.sin, 0.0, math.pi, 2.0),
    (math.exp, 0.0, 1.0, math.e - 1.0),
    (lambda x: 1.0 / (1.0 + x**2), 0.0, 1.0, math.pi / 4.0),
]


@pytest.mark.parametrize("f,a,b,exact", TEST_CASES)
def test_midpoint_against_known_integrals(f, a, b, exact):
    result = midpoint(f, a, b, n=10_000)
    assert result == pytest.approx(exact, rel=1e-6, abs=1e-8)


@pytest.mark.parametrize("f,a,b,exact", TEST_CASES)
def test_trapezoidal_against_known_integrals(f, a, b, exact):
    result = trapezoidal(f, a, b, n=10_000)
    assert result == pytest.approx(exact, rel=1e-6, abs=1e-8)


def test_zero_width_interval_returns_zero():
    assert midpoint(math.sin, 1.0, 1.0, n=10) == pytest.approx(0.0)
    assert trapezoidal(math.sin, 1.0, 1.0, n=10) == pytest.approx(0.0)


@pytest.mark.parametrize("bad_n", [0, -1, -10])
def test_invalid_n_raises_value_error(bad_n):
    with pytest.raises(ValueError):
        midpoint(math.sin, 0.0, 1.0, bad_n)
    with pytest.raises(ValueError):
        trapezoidal(math.sin, 0.0, 1.0, bad_n)


def test_non_integer_n_raises_type_error():
    with pytest.raises(TypeError):
        midpoint(math.sin, 0.0, 1.0, 10.5)
    with pytest.raises(TypeError):
        trapezoidal(math.sin, 0.0, 1.0, 10.5)


def test_error_reduces_when_n_is_doubled_for_sine_integral():
    exact = 2.0
    for method in (midpoint, trapezoidal):
        err_100 = abs(method(math.sin, 0.0, math.pi, 100) - exact)
        err_200 = abs(method(math.sin, 0.0, math.pi, 200) - exact)
        ratio = err_100 / err_200
        assert ratio == pytest.approx(4.0, rel=0.05)

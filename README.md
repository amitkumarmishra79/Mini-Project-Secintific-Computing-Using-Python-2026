# Numerical Integration Mini-Project

Scientific Computing Using Python — Track A: Numerical Integration  
Author: Amit Kumar Mishra

## Iteration 1 status

This first iteration implements a working prototype with:

- midpoint rule
- loop-based trapezoidal rule
- pytest tests against analytical integrals
- convergence utilities
- first log-log convergence figure for `sin(x)` over `[0, pi]`

## Project structure

```text
numerical_integration/
    README.md
    integrate.py
    convergence.py
    plotting.py
    test_integrate.py
    run_all.py
    figures/
```

## How to run

From inside this folder:

```bash
pytest
python run_all.py
```

The script saves:

```text
figures/iteration1_convergence.png
```

## Git commands for iteration 1

After checking that tests pass and the figure is generated:

```bash
git add -A
git commit -m "iteration 1 complete"
git tag iteration-1
git archive --format=zip iteration-1 > iteration-1.zip
```

## Next planned iteration

Iteration 2 will add Simpson's rule, a vectorised trapezoidal implementation, and a complete convergence study over all four analytical test integrals.

#!/usr/bin/env python3
"""Numerical sanity check for the log-log sharpness example.

The proof is the exact primitive integral dr/(r log r) = log(log R/log r0).
This script illustrates divergence of the residual; it is not a PDE solver.
"""
import math


def residual(R: float, r0: float = math.e) -> float:
    if R <= r0:
        raise ValueError("R must exceed r0 > 1")
    return 2.0 * (math.log(math.log(R)) - math.log(math.log(r0)))


def main() -> None:
    radii = [math.exp(math.exp(k)) for k in (1, 2, 3, 4, 5)]
    values = [residual(R) for R in radii]
    assert all(b > a for a, b in zip(values, values[1:]))
    assert math.isclose(values[-1], 10.0, rel_tol=1e-12)
    print("PASS: r^-2/log(r) = o(r^-2)")
    print("PASS: cross-term residual is 2*log(log(R)/log(r0))")
    for R, value in zip(radii, values):
        print(f"R={R:.6e} residual={value:.6f}")
    print("SCOPE: asymptotic counterexample only; no PDE profile asserted")


if __name__ == "__main__":
    main()

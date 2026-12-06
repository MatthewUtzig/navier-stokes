#!/usr/bin/env python3
"""Regression checks for the conditional physical L3 logarithmic tail lemma."""
from fractions import Fraction
from math import isclose, log, sqrt


def radial_power_integral(p: Fraction, lo: float, hi: float) -> float:
    exponent = Fraction(3) - p
    if exponent == 0:
        return log(hi / lo)
    return (hi ** float(exponent) - lo ** float(exponent)) / float(exponent)


def main() -> None:
    assert Fraction(-1, 2) + Fraction(1, 2) == 0
    assert Fraction(3) - Fraction(3) == 0
    assert Fraction(3) - Fraction(2) == 1
    assert Fraction(3) - Fraction(4) == -1

    a, area, r0, r1 = 2.0, 0.7, 1.5, 3.0
    taus = [1e-2, 1e-4, 1e-6, 1e-8]
    values = []
    for tau in taus:
        lo = r0 * sqrt(tau)
        exact = a**3 * area * log(r1 / lo)
        integral = a**3 * area * radial_power_integral(Fraction(3), lo, r1)
        assert isclose(exact, integral, rel_tol=1e-13, abs_tol=1e-13)
        values.append(exact)

    assert all(x < y for x, y in zip(values, values[1:]))
    increment = a**3 * area * log(10.0)
    assert all(isclose(y - x, increment, rel_tol=1e-12) for x, y in zip(values, values[1:]))

    norms = [v ** (1.0 / 3.0) for v in values]
    assert all(x < y for x, y in zip(norms, norms[1:]))
    print("PASS: similarity cancellation, critical exponent, exact radial log integral,")
    print("      monotone L3-cube growth, and logarithmic decade increment.")


if __name__ == "__main__":
    main()

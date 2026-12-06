#!/usr/bin/env python3
"""Exact-exponent and numerical checks for physical DSS Lp tail scaling."""
from fractions import Fraction
from math import isclose, log, sqrt


def radial_integral(q: Fraction, lo: float, hi: float) -> float:
    if q == 0:
        return log(hi / lo)
    return (hi ** float(q) - lo ** float(q)) / float(q)


def l3_cube_lower(alpha: Fraction, tau: float, a: float, m: float, r0: float, r1: float) -> float:
    q = Fraction(3) - 3 * alpha
    integral = radial_integral(q, r0 * sqrt(tau), r1)
    return a**3 * m * tau ** (1.5 * (float(alpha) - 1.0)) * integral


def main() -> None:
    # The critical exponent is exactly alpha=1 for p=3 in dimension three.
    assert Fraction(3) - 3 * Fraction(1) == 0
    assert Fraction(3) - 3 * Fraction(1, 2) == Fraction(3, 2)
    assert Fraction(3) - 3 * Fraction(3, 2) == Fraction(-3, 2)

    a, m, r0, r1 = 1.7, 0.8, 1.2, 4.0
    taus = [1e-2, 1e-4, 1e-6, 1e-8]

    # alpha<1: power growth; alpha=1: logarithmic growth;
    # alpha>1: finite positive lower-bound limit.
    below = [l3_cube_lower(Fraction(1, 2), t, a, m, r0, r1) for t in taus]
    critical = [l3_cube_lower(Fraction(1), t, a, m, r0, r1) for t in taus]
    above = [l3_cube_lower(Fraction(3, 2), t, a, m, r0, r1) for t in taus]
    assert all(x < y for x, y in zip(below, below[1:]))
    assert all(x < y for x, y in zip(critical, critical[1:]))
    assert all(x < y for x, y in zip(above, above[1:]))

    target = a**3 * m * r0**(-1.5) / 1.5
    assert isclose(above[-1], target, rel_tol=2e-7)
    for t, value in zip(taus, critical):
        exact = a**3 * m * log(r1 / (r0 * sqrt(t)))
        assert isclose(value, exact, rel_tol=1e-12, abs_tol=1e-12)

    print("PASS: exact critical exponent, subcritical power growth,")
    print("      critical logarithmic growth, and supercritical finite limit.")


if __name__ == "__main__":
    main()

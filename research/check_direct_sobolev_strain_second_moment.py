#!/usr/bin/env python3
"""Exact-rational regression checks for the direct Sobolev strain bound.

This checks the finite-dimensional algebra and interpolation exponents only.
It does not prove the continuum Sobolev inequality or any profile hypotheses.
"""
from fractions import Fraction as F
from itertools import product
from math import isclose, pi, sqrt


def pointwise_terms(spectrum, skew_entries):
    """Return exact LHS/RHS for lambda_max(S)^2 |curl W|^2 <= |grad W|^4/3.

    S is diagonal trace-free; skew_entries are the three independent entries
    of K=(grad W-grad W^T)/2. Orthogonal invariance permits diagonalizing S.
    """
    lam = max(spectrum)
    s2 = sum(x * x for x in spectrum)
    k_components2 = sum(x * x for x in skew_entries)
    omega2 = 4 * k_components2
    grad2 = s2 + 2 * k_components2
    return lam * lam * omega2, grad2 * grad2 / 3, lam * lam, s2


def main():
    s_values = tuple(map(F, ("-2", "-1", "-1/2", "0", "1/2", "1", "2")))
    k_values = tuple(map(F, ("-1", "-1/2", "0", "1/2", "1")))
    checked = 0
    for x, y in product(s_values, repeat=2):
        spectrum = (x, y, -x - y)
        for a, b, c in product(k_values, repeat=3):
            lhs, rhs, lam2, s2 = pointwise_terms(spectrum, (a, b, c))
            assert lhs <= rhs, (spectrum, (a, b, c), lhs, rhs)
            assert lam2 <= F(2, 3) * s2, (spectrum, lam2, s2)
            checked += 1

    # Sharpness: |S|_F^2=|K|_F^2=3/2 and |Omega|^2=3.
    equality = pointwise_terms(
        (F(1), F(-1, 2), F(-1, 2)),
        (F(1, 2), F(1, 2), F(1, 2)),
    )
    assert equality[0] == equality[1] == F(3)

    # L^4 interpolation: 1/4 = (1/4)(1/2) + (3/4)(1/6).
    theta = F(1, 4)
    assert theta / 2 + (1 - theta) / 6 == F(1, 4)
    assert 4 * theta == 1 and 4 * (1 - theta) == 3

    # Check the displayed closed form for C_S^3/3 numerically.
    cs = 2 ** (2 / 3) / (sqrt(3) * pi ** (2 / 3))
    assert isclose(cs ** 3 / 3, 4 / (9 * sqrt(3) * pi ** 2), rel_tol=1e-14)

    print(f"PASS: direct pointwise strain bound on {checked} exact-rational cases")
    print("PASS: sharp 1/3 equality case and sharp trace-free 2/3 spectral factor")
    print("PASS: L2-L6 interpolation exponents and Sobolev constant identity")


if __name__ == "__main__":
    main()

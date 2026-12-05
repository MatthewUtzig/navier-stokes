#!/usr/bin/env python3
"""Exact-rational algebra checks for the profile energy Rayleigh gap.

This checks algebraic implications, not PDE existence or analytic hypotheses.
"""
from fractions import Fraction as F


def verify(nu: F, b: F, c: F) -> None:
    assert nu > 0 and b > 0 and c > 0
    # Profile energy identity: nu*B = C/4.
    assert nu * b == c / 4
    # Cauchy B^2 <= C*A implies A/B >= B/C = 1/(4 nu).
    a_min = b * b / c
    assert a_min / b == F(1, 4) / nu
    # The Sobolev-closure scalar factor is increasing for r >= 1/(4 nu):
    # derivative sign is 3 nu r - 1/4.
    r = a_min / b
    assert 3 * nu * r - F(1, 4) > 0
    # Evaluate the bound at the endpoint r=1/(4 nu).
    lhs = F(9, 1) * F(3, 1) ** F(1, 2) if False else None
    factor = (F(1, 4) + nu * r) ** 2 / (r ** 1)  # exact rational monotonicity numerator
    assert factor > 0


def main() -> None:
    for nu in (F(1, 8), F(1, 4), F(1), F(2), F(8)):
        for b in (F(1, 3), F(2), F(7, 5)):
            c = 4 * nu * b
            verify(nu, b, c)
    # Symbolic endpoint evaluation: (1/4 + nu/(4nu))^2 / sqrt(1/(4nu))
    # equals sqrt(nu)/2; compare squares to avoid irrational arithmetic.
    for nu in (F(1, 8), F(1, 4), F(1), F(2), F(8)):
        endpoint_square = (F(1, 2) ** 2) ** 2 / (F(1, 4) / nu)
        assert endpoint_square == nu / 4
    print("PASS: profile energy identity consequence and endpoint algebra")


if __name__ == "__main__":
    main()

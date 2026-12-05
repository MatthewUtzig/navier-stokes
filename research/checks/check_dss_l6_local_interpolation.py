#!/usr/bin/env python3
"""Exact-rational coefficient and scaling checks for the local Caccioppoli lemma.

This does not numerically test the functional inequality or prove the PDE
hypotheses used by the conditional DSS application.
"""
from fractions import Fraction as F


def main() -> None:
    # Archimedean pi < 22/7 and sqrt(3) < 26/15 are analytic inputs.
    assert F(26, 15) ** 2 > 3

    q = F(704, 21)  # (32/3) * (22/7)
    assert q < F(42, 13) ** 3
    assert q < F(81, 25) ** 3

    # Upper bound for 2*sqrt(3)*(32*pi/3)^(1/3).
    c1 = F(52, 15) * F(42, 13)
    assert c1 == F(56, 5)

    # Upper bound for 4*(32*pi/3)^(2/3).
    c2 = 4 * F(81, 25) ** 2
    assert c2 == F(26244, 625)
    assert c2 < 42

    # Under f_lambda(x)=lambda^alpha f(lambda*x), with R_lambda=R/lambda,
    # each side of the nested-ball inequality has degree 2*alpha-1.
    alpha = F(7, 3)
    lhs_degree = 2 * alpha - 1
    mixed_degree = -1 + (alpha - F(1, 2)) + (alpha + F(1, 2))
    l6_square_degree = 2 * (alpha - F(1, 2))
    assert lhs_degree == mixed_degree == l6_square_degree

    print("PASS: rational coefficient bounds and local scaling identity")
    print("Scope: coefficient algebra only; analytic proof is in the companion note.")


if __name__ == "__main__":
    main()

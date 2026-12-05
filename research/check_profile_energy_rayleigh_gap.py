#!/usr/bin/env python3
"""Exact-rational algebra checks for the profile energy Rayleigh gap.

This checks algebraic implications, not PDE existence or analytic hypotheses.
"""
from fractions import Fraction as F


def verify(nu: F, b: F) -> None:
    assert nu > 0 and b > 0
    c = 4 * nu * b  # exact profile energy identity nu*B = C/4
    # Cauchy B^2 <= C*A gives A/B >= B/C = 1/(4 nu).
    a_min = b * b / c
    r0 = a_min / b
    assert r0 == F(1, 4) / nu

    # For f(r)=(1/4+nu*r)^2/sqrt(r), the derivative has the
    # sign of 3*nu*r-1/4. Check it on and above the endpoint.
    def derivative_numerator(r: F) -> F:
        return 3 * nu * r - F(1, 4)

    def f_squared(r: F) -> F:
        return (F(1, 4) + nu * r) ** 4 / r

    assert derivative_numerator(r0) > 0
    for multiplier in (F(1), F(3, 2), F(2), F(5)):
        r = multiplier * r0
        assert derivative_numerator(r) > 0
        assert f_squared(r) >= f_squared(r0)


def main() -> None:
    for nu in (F(1, 8), F(1, 4), F(1), F(2), F(8)):
        for b in (F(1, 3), F(2), F(7, 5)):
            verify(nu, b)
        # At r=1/(4 nu), f(r)=sqrt(nu)/2; compare squares exactly.
        r0 = F(1, 4) / nu
        f_endpoint_squared = (F(1, 4) + nu * r0) ** 4 / r0
        assert f_endpoint_squared == nu / 4
    print("PASS: profile energy gap, monotonicity, and endpoint algebra")


if __name__ == "__main__":
    main()

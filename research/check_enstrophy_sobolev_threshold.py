#!/usr/bin/env python3
"""Exact-rational regression check for the Sobolev threshold minimizer.

The cutoff-boundary power counts are checked separately by
check_enstrophy_critical_tail_boundary.py.  This script checks only the
one-variable optimization used in CUTOFF_ENSTROPHY_TAIL_IDENTITY.md.
"""
from fractions import Fraction as Q


def derivative_numerator(nu: Q, x: Q) -> Q:
    """Numerator of d/dx [(nu*x + 1/4)^2 * x^(-3/2)]."""
    return (nu * x + Q(1, 4)) * (4 * nu * x - 3)


def main() -> None:
    for nu in (Q(1, 2), Q(1), Q(2), Q(3, 2)):
        x_star = Q(3, 4) / nu
        assert derivative_numerator(nu, x_star) == 0
        assert derivative_numerator(nu, x_star / 2) < 0
        assert derivative_numerator(nu, 2 * x_star) > 0

        # The square of the minimum is rational and equals (4*nu/3)^3.
        minimum_squared = (nu * x_star + Q(1, 4)) ** 4 / x_star**3
        expected_squared = (4 * nu / 3) ** 3
        assert minimum_squared == expected_squared
        print(f"nu={nu}: unique minimizer D/G={x_star}; squared minimum={minimum_squared}")

    print("PASS: Sobolev enstrophy-threshold minimizer checks")


if __name__ == "__main__":
    main()

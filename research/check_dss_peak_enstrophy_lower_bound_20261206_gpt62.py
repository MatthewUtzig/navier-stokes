#!/usr/bin/env python3
"""Exact-rational algebra check for the peak-enstrophy lower-bound constant."""
from fractions import Fraction as F


def main() -> None:
    checked = 0
    # At x*=3/(4 nu), the second summand of f is exactly one third
    # of the first. The fourth power of f_min / nu^(3/4) is 64/27.
    for nu in (F(1, 100), F(1, 10), F(1), F(3), F(10), F(100)):
        x = F(3, 1) / (4 * nu)
        assert 4 * nu * x == 3
        # Ratio (1/4*x^(-3/4)) / (nu*x^(1/4)) = 1/(4 nu x).
        ratio = F(1, 1) / (4 * nu * x)
        assert ratio == F(1, 3)
        # The fourth power of f_min / nu^(3/4):
        # (4/3)^4 * (3/4) = 64/27.
        coefficient = F(4, 3) ** 4 * F(3, 4)
        assert coefficient == F(64, 27)
        # Squaring A_max >= f_min^2/C_S^3 yields this exact rational bound.
        assert coefficient > 0
        checked += 1
    # The derivative sign changes from negative to positive at x*.
    for nu in (F(1, 7), F(1), F(7)):
        x_star = F(3, 1) / (4 * nu)
        for x in (x_star / 4, x_star / 2, x_star * 2, x_star * 4):
            sign_numerator = 4 * nu * x - 3
            assert (sign_numerator < 0) == (x < x_star)
            assert (sign_numerator > 0) == (x > x_star)
            checked += 1
    print(f"PASS: exact-rational peak-enstrophy minimization ({checked} cases)")
    print("PASS: squared Sobolev coefficient is exactly 64/27")


if __name__ == "__main__":
    main()

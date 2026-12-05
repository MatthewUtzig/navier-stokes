#!/usr/bin/env python3
"""Exact exponent checks for the cutoff-enstrophy tail estimates.

The factors below are powers of R on the annulus R <= |y| <= 2R:
volume, cutoff derivatives, and the assumed field/pressure decay.
This checks the bookkeeping in CUTOFF_ENSTROPHY_TAIL_IDENTITY.md;
it is not a proof of the PDE estimates or the profile hypotheses.
"""
from fractions import Fraction as Q


def shell_power(*powers: int) -> Q:
    return sum((Q(power) for power in powers), Q(0))


def main() -> None:
    # Each tuple lists the exponents of all factors in the corresponding
    # annular integral.  A negative result means the boundary term vanishes.
    checks = {
        "T_R": ((3, -1, -1, -2), -1),
        "A_R": ((3, -1, -1, -2), -1),
        "Y_R first term": ((3, -1, 1, -2, -2), -1),
        "Y_R second term": ((3, 0, -4), -1),
        "C_R first term": ((3, -1, -1, -2, -2), -3),
        "C_R second term": ((3, -1, -1, -4), -3),
        "P_R": ((3, -2, -1, -3), -3),
        "tail of G": ((3, -4), -1),
        "tail of D and N": ((3, -6), -3),
    }
    for name, (factors, expected) in checks.items():
        actual = shell_power(*factors)
        assert actual == expected, (name, actual, expected)
        print(f"{name}: R^{actual} (expected R^{expected})")

    drift = 1 - Q(3, 4)
    assert drift == Q(1, 4)
    print(f"3D similarity-drift coefficient: {drift}")

    # Check the unique minimizer in the Sobolev lower-bound optimization.
    for nu in (Q(1, 2), Q(1), Q(2)):
        x_star = Q(3, 4) / nu
        derivative_numerator = lambda x: (nu * x + Q(1, 4)) * (4 * nu * x - 3)
        assert derivative_numerator(x_star) == 0
        assert derivative_numerator(x_star / 2) < 0
        assert derivative_numerator(2 * x_star) > 0
        minimum_squared = (nu * x_star + Q(1, 4)) ** 4 / x_star**3
        expected_squared = (4 * nu / 3) ** 3
        assert minimum_squared == expected_squared
        print(f"nu={nu}: Sobolev-threshold minimizer x=D/G={x_star}")

    print("PASS: cutoff enstrophy tail and Sobolev-threshold checks")


if __name__ == "__main__":
    main()

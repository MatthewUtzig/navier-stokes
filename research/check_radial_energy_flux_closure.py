#!/usr/bin/env python3
"""Exact-rational regression for the radial local-energy flux coefficients.

This checks dimensional coefficients and decay exponents only. It does not
verify the Navier--Stokes profile or the analytic integration-by-parts proof.
"""

from fractions import Fraction as Q


def drift_residual_after_divergence(dimension):
    # (1/2) W·W - (1/4) div(y |W|^2) leaves (2-d)/4 |W|^2.
    return Q(2 - dimension, 4)


def radial_shell_residual(dimension):
    # The radial derivative of (r/4) M contributes +1/4 M.
    return drift_residual_after_divergence(dimension) + Q(1, 4)


def main():
    expected = {
        2: Q(1, 4),
        3: Q(0),
        4: Q(-1, 4),
        5: Q(-1, 2),
    }
    for dimension, value in expected.items():
        actual = radial_shell_residual(dimension)
        assert actual == value, (dimension, actual, value)

    # In 3D, the shell drift coefficient cancels exactly.
    assert radial_shell_residual(3) == 0

    # With W~r^-1, grad W~r^-2, q~r^-2:
    # r^2 W^3, r^2 q W, and r^2 W grad W are all O(r^-1).
    flux_exponents = {
        "convective": 2 + 3 * (-1),
        "pressure": 2 + (-2) + (-1),
        "viscous": 2 + (-1) + (-2),
    }
    assert set(flux_exponents.values()) == {-1}

    # The shell dissipation r^2 |grad W|^2 is O(r^-2).
    dissipation_exponent = 2 + 2 * (-2)
    assert dissipation_exponent == -2

    print("PASS: exact 3D drift coefficient cancels in the radial shell identity.")
    print(f"PASS: non-drift radial flux exponents are {flux_exponents}.")
    print(f"PASS: radial shell dissipation exponent is {dissipation_exponent}.")


if __name__ == "__main__":
    main()

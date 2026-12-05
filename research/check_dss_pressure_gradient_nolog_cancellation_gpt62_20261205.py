#!/usr/bin/env python3
"""Exact-rational checks for the DSS pressure-kernel moment cancellation.

This checks the spherical moment algebra and the radial power ledger only.
It does not verify the Navier--Stokes profile, the singular-integral estimate,
or the pressure normalization.
"""
from fractions import Fraction
from itertools import product


def delta(a: int, b: int) -> int:
    return int(a == b)


def angular_second(a: int, b: int) -> Fraction:
    """(4 pi)^-1 integral_S2 theta_a theta_b."""
    return Fraction(delta(a, b), 3)


def angular_fourth(a: int, b: int, c: int, d: int) -> Fraction:
    """(4 pi)^-1 integral_S2 theta_a theta_b theta_c theta_d."""
    pairings = (
        delta(a, b) * delta(c, d)
        + delta(a, c) * delta(b, d)
        + delta(a, d) * delta(b, c)
    )
    return Fraction(pairings, 15)


def normalized_first_moment(i: int, j: int, k: int, ell: int) -> Fraction:
    """(4 pi)^-1 integral theta_ell H_ijk(theta), with 4 pi cancelled."""
    linear = 3 * (
        delta(i, k) * angular_second(ell, j)
        + delta(j, k) * angular_second(ell, i)
        + delta(i, j) * angular_second(ell, k)
    )
    cubic = 15 * angular_fourth(ell, i, j, k)
    return linear - cubic


def check_moments() -> int:
    values = [
        normalized_first_moment(i, j, k, ell)
        for i, j, k, ell in product(range(3), repeat=4)
    ]
    assert len(values) == 81
    assert all(value == 0 for value in values)
    return len(values)


def check_power_ledger() -> None:
    # Near: |H|~r^-4, Taylor remainder~R^-4 r^2, volume~r^2 dr.
    near_radial_power = Fraction(-4 + 2 + 2)
    near_R_power = Fraction(-4 + 1)  # R^-4 times radial length R.

    # Middle: |H|~R^-4 and integral |f| over |y|<=2R is O(R).
    middle_R_power = Fraction(-4 + 1)

    # Outer: |H|~r^-4, |f|~r^-2, volume~r^2 dr; integrate r^-4 dr.
    outer_radial_power = Fraction(-4)
    outer_R_power = Fraction(-3)

    # Pressure boundary: area R^2, pressure tail R^-2, velocity R^-1.
    pressure_flux_power = Fraction(2 - 2 - 1)

    # Spherical trace error is radial remainder O(R^-1) divided by R.
    trace_error_power = Fraction(-1 - 1)

    assert near_radial_power == 0
    assert near_R_power == -3
    assert middle_R_power == -3
    assert outer_radial_power == -4
    assert outer_R_power == -3
    assert pressure_flux_power == -1
    assert trace_error_power == -2


def main() -> None:
    count = check_moments()
    check_power_ledger()
    print(f"PASS: {count} exact first-moment cases; all vanish")
    print("PASS: near/middle/outer pressure-gradient scales are R^-3")
    print("PASS: pressure flux is R^-1 and spherical-trace error is R^-2")
    print("LIMIT: checks algebra and powers, not the PDE or kernel theorem")


if __name__ == "__main__":
    main()

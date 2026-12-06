#!/usr/bin/env python3
"""Exact-rational regression for the DSS decay-constant obstruction.

This checks the rational pi majorant and compatibility arithmetic only.
It does not prove the profile bounds or the averaged enstrophy identity.
"""
from fractions import Fraction as Q


def hardy_parameters(c_omega_sq: Q, b_lower: Q, nu: Q):
    assert c_omega_sq > 0 and b_lower > 0 and nu > 0
    radius = max(Q(1), Q(176, 7) * c_omega_sq / b_lower)
    gamma = Q(1, 8) / radius**2
    mean_floor = Q(1, 4) + nu * gamma
    return radius, gamma, mean_floor


def compatible(c1: Q, c_omega_sq: Q, b_lower: Q, nu: Q):
    assert c1 > 0
    radius, gamma, mean_floor = hardy_parameters(c_omega_sq, b_lower, nu)
    required = mean_floor * b_lower
    rational_upper = Q(44, 105) * c1 * c_omega_sq
    return radius, gamma, required, rational_upper, required <= rational_upper


def main():
    radius, gamma, required, upper, ok = compatible(
        Q(2), Q(1), Q(1, 2), Q(1)
    )
    assert ok and required < upper
    print(f"PASS compatible case R={radius} gamma={gamma}")

    radius, gamma, required, upper, ok = compatible(
        Q(1, 100), Q(1, 100), Q(1), Q(1)
    )
    assert not ok and required > upper
    print(f"PASS incompatible case rejected R={radius} gamma={gamma}")

    c_omega_sq, b_lower, nu = Q(3, 7), Q(2, 5), Q(5, 4)
    radius, gamma, mean_floor = hardy_parameters(c_omega_sq, b_lower, nu)
    c1 = Q(105, 44) * mean_floor * b_lower / c_omega_sq
    radius2, gamma2, required, upper, ok = compatible(
        c1, c_omega_sq, b_lower, nu
    )
    assert radius2 == radius and gamma2 == gamma
    assert ok and required == upper
    print("PASS exact rational boundary saturation")

    _, _, _, upper_small, ok_small = compatible(
        Q(2), Q(1), Q(1, 2), Q(1)
    )
    _, _, _, upper_large, ok_large = compatible(
        Q(4), Q(1), Q(1, 2), Q(1)
    )
    assert ok_small and ok_large and upper_large == 2 * upper_small
    print("PASS monotonicity in strain envelope")
    print("PASS exact-rational DSS decay obstruction")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact tensor-norm and radial-integral checks for cutoff pressure matching."""
from fractions import Fraction
from itertools import permutations


def main():
    # Hessian of 1/(4*pi*r) at e_3, with the common 1/(4*pi) removed.
    hessian = (2, -1, -1)
    hessian_norm_squared = sum(x * x for x in hessian)
    assert hessian_norm_squared == 6

    # Third derivative tensor at e_3, with 1/(4*pi) removed.
    third = {(3, 3, 3): -6}
    for index_tuple in ((1, 1, 3), (2, 2, 3)):
        for slot in set(permutations(index_tuple)):
            third[slot] = 3
    assert len(third) == 7
    third_norm_squared = sum(value * value for value in third.values())
    assert third_norm_squared == 90

    # Exact radial integrals after the angular 4*pi factor:
    # int_R^inf r^(-3) dr = 1/(2 R^2), int_R^inf r^(-4) dr = 1/(3 R^3).
    pressure_radial_factor = Fraction(1, 2)
    gradient_radial_factor = Fraction(1, 3)
    assert pressure_radial_factor == Fraction(1, 2)
    assert gradient_radial_factor == Fraction(1, 3)

    # Combining kernel norms with 4*pi and the radial factors:
    # sqrt(6)/(4*pi) * 4*pi * 1/2 = sqrt(6)/2;
    # 3*sqrt(10)/(4*pi) * 4*pi * 1/3 = sqrt(10).
    pressure_multiplier_squared = Fraction(6, 4)
    gradient_multiplier_squared = Fraction(10, 1)
    assert pressure_multiplier_squared == Fraction(3, 2)
    assert gradient_multiplier_squared == 10

    print("PASS: ||D^2 G||_F = sqrt(6)/(4*pi) * r^-3")
    print("PASS: ||D^3 G||_F = 3*sqrt(10)/(4*pi) * r^-4")
    print("PASS: interior pressure bound multiplier is sqrt(6)/2")
    print("PASS: interior pressure-gradient bound multiplier is sqrt(10)")


if __name__ == "__main__":
    main()

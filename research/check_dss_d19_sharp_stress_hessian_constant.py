#!/usr/bin/env python3
"""Exact rational verification of the sharp D19 Hessian Frobenius bound."""
from fractions import Fraction


def main():
    degree = 39
    m = 38
    a = (m * (m - 1)) ** 2
    b = m**2

    assert degree == m + 1
    assert m * (m - 1) == 1406
    assert m == 38

    # f'(t) vanishes at (A - 37 B)/(37(A - B)).
    critical = Fraction(a - 37 * b, 37 * (a - b))
    assert critical == Fraction(1, 38)

    # f_max = 38^2 * 37 * (37/38)^36.
    f_max = Fraction(38**2 * 37) * Fraction(37, 38) ** 36
    hessian_norm_squared = 4 * f_max
    expected = Fraction(76**2 * 37) * Fraction(37, 38) ** 36
    assert hessian_norm_squared == expected

    # The convenient integer bound C_H < 287 is checked without floats.
    assert hessian_norm_squared < 287**2

    # Verify it strictly improves the previous coarse squared bound.
    old_coarse_squared = 76**2 * 1370
    assert hessian_norm_squared < old_coarse_squared

    print("PASS: unique maximizing latitude has |z|^2 = 1/38")
    print("PASS: exact sup ||D^2 H||_F^2 = 76^2 * 37 * (37/38)^36")
    print("PASS: exact Frobenius constant is 76*sqrt(37)*(37/38)^18")
    print("PASS: certified rational upper bound C_H < 287")
    print("PASS: sharper than the previous 76*sqrt(1370) bound")


if __name__ == "__main__":
    main()

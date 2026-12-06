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

    # For t=|z|^2, f(t)=A*t*(1-t)^36+B*(1-t)^37.
    # Its unique interior critical point is (A-37B)/(37(A-B)).
    critical = Fraction(a - 37 * b, 37 * (a - b))
    assert critical == Fraction(1, 38)

    # The endpoint values are f(0)=B and f(1)=0; the critical point is
    # the global maximum because the factored derivative changes + to -.
    f_max = Fraction(38**2 * 37) * Fraction(37, 38) ** 36
    assert f_max > b

    hessian_norm_squared = 4 * f_max
    expected = Fraction(76**2 * 37) * Fraction(37, 38) ** 36
    assert hessian_norm_squared == expected

    # Exact integer comparison proves C_H < 287 without floating point.
    assert hessian_norm_squared < 287**2

    # Strictly improves the former coarse bound.
    old_coarse_squared = 76**2 * 1370
    assert hessian_norm_squared < old_coarse_squared

    print("PASS: unique maximizing latitude has |z|^2 = 1/38")
    print("PASS: sup ||D^2 H||_F^2 = 76^2 * 37 * (37/38)^36")
    print("PASS: C_H = 76*sqrt(37)*(37/38)^18 < 287")
    print("PASS: exact bound improves 76*sqrt(1370)")


if __name__ == "__main__":
    main()

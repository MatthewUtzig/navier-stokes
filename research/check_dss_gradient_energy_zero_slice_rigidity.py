#!/usr/bin/env python3
"""Exact-rational algebra checks for the DSS gradient-energy identity.

This checks the drift coefficient, interpolation/Young exponents, and the
sharp trace-free 3x3 cubic inequality on a finite exact-rational test set.
It does not prove the PDE energy identity or the profile hypotheses.
"""
from fractions import Fraction
from itertools import product


def trace(a):
    return sum(a[i][i] for i in range(3))


def frobenius_sq(a):
    return sum(x * x for row in a for x in row)


def gradient_cubic(a):
    # <A^2,A>_F = sum_{i,j,k} A_ij A_jk A_ik
    return sum(
        a[i][j] * a[j][k] * a[i][k]
        for i in range(3)
        for j in range(3)
        for k in range(3)
    )


def check_energy_coefficients():
    drift = Fraction(-3, 4)
    differentiated_zeroth_order = Fraction(1, 1)
    assert drift + differentiated_zeroth_order == Fraction(1, 4)


def check_gagliardo_nirenberg_and_young_exponents():
    # 1/3 = (1/2)(1/2) + (1/2)(1/6)
    assert Fraction(1, 3) == Fraction(1, 2) * Fraction(1, 2) + Fraction(1, 2) * Fraction(1, 6)
    # A^(3/2) B^(3/2) -> epsilon B^2 + C_epsilon A^6
    assert Fraction(3, 2) * Fraction(4, 3) == 2
    assert Fraction(3, 2) * 4 == 6


def check_tracefree_cubic_bound():
    tested = 0
    for entries in product((-1, 0, 1), repeat=9):
        a = tuple(tuple(entries[3 * i + j] for j in range(3)) for i in range(3))
        if trace(a) != 0:
            continue
        n2 = frobenius_sq(a)
        c = gradient_cubic(a)
        assert 6 * c * c <= n2**3, (a, c, n2)
        tested += 1

    sharp = ((2, 0, 0), (0, -1, 0), (0, 0, -1))
    assert trace(sharp) == 0
    assert 6 * gradient_cubic(sharp)**2 == frobenius_sq(sharp)**3
    assert tested > 0
    return tested


def main():
    check_energy_coefficients()
    check_gagliardo_nirenberg_and_young_exponents()
    tested = check_tracefree_cubic_bound()
    print(f"PASS: coefficients, GN/Young exponents, and {tested} trace-free matrices")


if __name__ == "__main__":
    main()

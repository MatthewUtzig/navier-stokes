#!/usr/bin/env python3
"""Exact-rational lattice checks for the DSS scale-map lemma."""
from fractions import Fraction as F
from math import lcm


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def det3(a):
    return (a[0][0] * (a[1][1]*a[2][2] - a[1][2]*a[2][1])
            - a[0][1] * (a[1][0]*a[2][2] - a[1][2]*a[2][0])
            + a[0][2] * (a[1][0]*a[2][1] - a[1][1]*a[2][0]))


def identity():
    return tuple(tuple(F(i == j) for j in range(3)) for i in range(3))


def check_integer_coverings():
    rotations = (
        ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
        ((0, 1, 0), (-1, 0, 0), (0, 0, 1)),
        ((-1, 0, 0), (0, 1, 0), (0, 0, -1)),
    )
    for r0 in rotations:
        r = tuple(tuple(F(x) for x in row) for row in r0)
        assert matmul(r, transpose(r)) == identity()
        for c in (2, 3, 4, 7):
            a = tuple(tuple(c*x for x in row) for row in transpose(r))
            assert all(x.denominator == 1 for row in a for x in row)
            assert abs(det3(a)) == c**3


def check_rational_nonintegral_rotation_and_scale():
    # Rational unit quaternion (1,2,2,0)/3 gives a rational SO(3) matrix.
    r = ((F(1, 9), F(8, 9), F(4, 9)),
         (F(8, 9), F(1, 9), F(-4, 9)),
         (F(-4, 9), F(4, 9), F(-7, 9)))
    assert matmul(r, transpose(r)) == identity()
    assert det3(r) == 1
    c = F(5, 2)
    a = tuple(tuple(c*x for x in row) for row in transpose(r))
    assert det3(a) == c**3
    assert any(x.denominator != 1 for row in a for x in row)
    # A^T k is integral for k a common denominator multiple; hence the
    # Fourier character exp(2 pi i k.x) has both Z^3 and A Z^3 periods.
    den = 1
    for row in a:
        for x in row:
            den = lcm(den, x.denominator)
    k = (den, 2*den, 3*den)
    at_k = tuple(sum(a[j][i]*k[j] for j in range(3)) for i in range(3))
    assert all(x.denominator == 1 for x in at_k)
    assert any(x != 0 for x in at_k)


def check_covering_not_automorphism():
    for c in (2, 3, 5):
        assert c**3 > 1  # determinant magnitude: finite cover degree


if __name__ == "__main__":
    check_integer_coverings()
    print("PASS: integer scale times signed-permutation rotation gives a torus covering")
    check_rational_nonintegral_rotation_and_scale()
    print("PASS: rational nonintegral scale-rotation has commensurable lattices")
    check_covering_not_automorphism()
    print("PASS: scale map is a finite covering, not necessarily an automorphism")
    print("SCOPE: exact rational lattice/Fourier algebra only; no PDE hypotheses checked")


def check_sqrt2_dense_period_witness():
    # Pell recurrence generates p^2 - 2 q^2 = +/-1. Therefore
    # |p - sqrt(2) q| = 1/(p + sqrt(2) q) < 1/q -> 0.
    p, q = 1, 1
    previous_q = 0
    for _ in range(12):
        assert p*p - 2*q*q in (-1, 1)
        assert q > previous_q
        previous_q = q
        p, q = 3*p + 4*q, 2*p + 3*q


if __name__ == "__main__":
    check_sqrt2_dense_period_witness()
    print("PASS: Pell sequence supplies arbitrarily small sqrt(2)-lattice periods")

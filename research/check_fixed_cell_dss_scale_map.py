#!/usr/bin/env python3
"""Exact-rational lattice checks for the DSS scale-map lemma.

This is an algebraic regression only, not a PDE proof.
"""
from fractions import Fraction


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def det3(a):
    return (a[0][0] * (a[1][1]*a[2][2] - a[1][2]*a[2][1])
            - a[0][1] * (a[1][0]*a[2][2] - a[1][2]*a[2][0])
            + a[0][2] * (a[1][0]*a[2][1] - a[1][1]*a[2][0]))


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))


def check_signed_permutation_integer_scale():
    rotations = (
        ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
        ((0, 1, 0), (-1, 0, 0), (0, 0, 1)),
        ((-1, 0, 0), (0, 1, 0), (0, 0, -1)),
    )
    for r0 in rotations:
        r = tuple(tuple(Fraction(x) for x in row) for row in r0)
        assert matmul(r, transpose(r)) == tuple(
            tuple(Fraction(i == j) for j in range(3)) for i in range(3))
        for c in (2, 3, 4, 7):
            a = tuple(tuple(c * x for x in row) for row in transpose(r))
            assert all(x.denominator == 1 for row in a for x in row)
            assert abs(det3(a)) == c ** 3
            # A Z^3 subset Z^3; the induced map is a finite torus covering.
            assert all(x.denominator == 1 for row in a for x in row)


def check_nonunimodular_covering_is_not_an_automorphism():
    # For c>1, det(c R^T)= +/- c^3, so this is a covering, not a
    # one-to-one torus automorphism. Haar measure is nevertheless preserved.
    r = ((Fraction(1), Fraction(0), Fraction(0)),
         (Fraction(0), Fraction(1), Fraction(0)),
         (Fraction(0), Fraction(0), Fraction(1)))
    for c in (2, 3, 5):
        a = tuple(tuple(c*x for x in row) for row in transpose(r))
        assert abs(det3(a)) == c**3
        assert abs(det3(a)) > 1


if __name__ == "__main__":
    check_signed_permutation_integer_scale()
    print("PASS: integer scale times signed-permutation rotation gives integer lattice map")
    check_nonunimodular_covering_is_not_an_automorphism()
    print("PASS: scale map is a finite covering, not necessarily a torus automorphism")
    print("SCOPE: exact rational lattice algebra only; no PDE hypotheses checked")

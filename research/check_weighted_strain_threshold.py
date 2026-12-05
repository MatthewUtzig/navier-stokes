#!/usr/bin/env python3
"""Exact finite-dimensional regression checks for the cubic matrix bound.

This checks |sum_jik A[j,k] A[i,k] A[j,i]| <= ||A||_F^3
for small integer matrices. It is a regression aid, not a proof of the
continuum integration-by-parts identity.
"""
from fractions import Fraction
from itertools import product


def cubic(A):
    n = len(A)
    return sum((A[j][k] * A[i][k] * A[j][i]
                for j in range(n) for i in range(n) for k in range(n)),
               Fraction(0))


def frobenius_sq(A):
    return sum((x*x for row in A for x in row), Fraction(0))


def check():
    checked = 0
    # Exhaust all 2x2 matrices with entries in {-1,0,1}.
    for entries in product((-1, 0, 1), repeat=4):
        A = ((Fraction(entries[0]), Fraction(entries[1])),
             (Fraction(entries[2]), Fraction(entries[3])))
        lhs = abs(cubic(A)) ** 2
        rhs = frobenius_sq(A) ** 3
        assert lhs <= rhs, (A, lhs, rhs)
        checked += 1
    # Equality cases include zero and rank-one aligned examples.
    assert cubic(((Fraction(1), Fraction(0)),
                  (Fraction(0), Fraction(0)))) == 1
    assert frobenius_sq(((Fraction(1), Fraction(0)),
                         (Fraction(0), Fraction(0)))) == 1
    print(f"PASS: {checked} exact rational 2x2 matrix cases")


if __name__ == "__main__":
    check()

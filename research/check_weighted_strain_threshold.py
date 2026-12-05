#!/usr/bin/env python3
"""Exact-rational regression checks for the cubic Frobenius bound.

Checks |sum_jik A[j,k] A[i,k] A[j,i]| <= ||A||_F^3
for every 2x2 and 3x3 matrix with entries in {-1,0,1}.
This is a finite-dimensional regression aid, not a proof of the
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


def check_dimension(n):
    checked = 0
    for entries in product((-1, 0, 1), repeat=n*n):
        A = tuple(tuple(Fraction(entries[i*n+j]) for j in range(n))
                  for i in range(n))
        assert abs(cubic(A)) ** 2 <= frobenius_sq(A) ** 3, (A, cubic(A))
        checked += 1
    return checked


def check():
    total = sum(check_dimension(n) for n in (2, 3))
    # A rank-one diagonal matrix attains equality in every dimension.
    for n in (2, 3):
        A = tuple(tuple(Fraction(int(i == 0 and j == 0)) for j in range(n))
                  for i in range(n))
        assert cubic(A) == 1
        assert frobenius_sq(A) == 1
    print(f"PASS: {total} exact-rational matrices across dimensions 2 and 3")


if __name__ == "__main__":
    check()

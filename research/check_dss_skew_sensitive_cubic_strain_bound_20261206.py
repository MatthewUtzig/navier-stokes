#!/usr/bin/env python3
"""Exact-rational checks for the skew-sensitive trace-free cubic bound."""
from fractions import Fraction as F
from itertools import product


def norm_sq(a):
    return sum((v*v for row in a for v in row), F(0))


def cubic(a):
    return sum((a[k][j]*a[i][k]*a[i][j]
                for i in range(3) for j in range(3) for k in range(3)), F(0))


def check():
    checked = 0
    for entries in product((-1, 0, 1), repeat=9):
        a = tuple(tuple(F(entries[3*i+j]) for j in range(3))
                  for i in range(3))
        if sum(a[i][i] for i in range(3)):
            continue
        s = tuple(tuple((a[i][j]+a[j][i])/2 for j in range(3))
                  for i in range(3))
        n2, s2, c = norm_sq(a), norm_sq(s), cubic(a)
        assert 6*c*c <= s2*n2*n2, (a, c, s2, n2)
        checked += 1
    sharp = ((F(2),F(0),F(0)),(F(0),F(-1),F(0)),(F(0),F(0),F(-1)))
    assert 6*cubic(sharp)**2 == norm_sq(sharp)**3
    print(f"PASS: strain-sensitive cubic bound on {checked} exact trace-free matrices")
    print("PASS: sharp symmetric equality case")


if __name__ == "__main__":
    check()

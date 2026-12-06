#!/usr/bin/env python3
"""Exact-rational regression checks for the general trace-free cubic bound."""
from fractions import Fraction as F
from itertools import product


def frob_sq(a):
    return sum((x*x for row in a for x in row), F(0))


def cubic(a):
    # <A^2,A>_F = sum_{i,j,k} A[k,j] A[i,k] A[i,j]
    return sum((a[k][j] * a[i][k] * a[i][j]
                for i in range(3) for j in range(3) for k in range(3)), F(0))


def split(a):
    s = tuple(tuple((a[i][j] + a[j][i]) / 2 for j in range(3))
              for i in range(3))
    o = tuple(tuple((a[i][j] - a[j][i]) / 2 for j in range(3))
              for i in range(3))
    return s, o


def triple_symmetric(s):
    return sum((s[i][j] * s[j][k] * s[k][i]
                for i in range(3) for j in range(3) for k in range(3)), F(0))


def check():
    checked = 0
    for entries in product((-1, 0, 1), repeat=9):
        a = tuple(tuple(F(entries[3*i+j]) for j in range(3))
                  for i in range(3))
        if sum(a[i][i] for i in range(3)) != 0:
            continue
        s, o = split(a)
        # In 3D every skew matrix has Omega^2 = w w^T - |w|^2 I.
        # Recover w=(Omega[2,1], Omega[0,2], Omega[1,0]).
        w = (o[2][1], o[0][2], o[1][0])
        wsw = sum((w[i] * s[i][j] * w[j]
                   for i in range(3) for j in range(3)), F(0))
        assert cubic(a) == triple_symmetric(s) - wsw
        n2 = frob_sq(a)
        assert 6 * cubic(a)**2 <= n2**3
        checked += 1

    sharp = ((F(2), F(0), F(0)),
             (F(0), F(-1), F(0)),
             (F(0), F(0), F(-1)))
    assert 6 * cubic(sharp)**2 == frob_sq(sharp)**3
    print(f"PASS: exact decomposition and sharp bound on {checked} trace-free matrices")
    print("PASS: equality at diag(2,-1,-1)")


if __name__ == "__main__":
    check()

#!/usr/bin/env python3
"""Exact representation-theoretic check of octahedral invariant harmonics.

The rotational octahedral group consists of 3x3 signed permutation matrices
with determinant +1. For each degree l, Reynolds averaging projects the
homogeneous polynomial representation onto its invariant subspace.

The dimension of invariant harmonic polynomials is
    dim Inv(P_l) - dim Inv(P_{l-2}),
by the equivariant Fischer decomposition P_l = H_l direct-sum r^2 P_{l-2}.
This is an exact finite-dimensional check; it says nothing about whether a
particular Navier--Stokes profile has octahedral symmetry.
"""
from fractions import Fraction
from itertools import permutations, product
from math import factorial


def det3(a):
    return (
        a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
        - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
        + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
    )


def group():
    out = []
    for p in permutations(range(3)):
        for s in product((-1, 1), repeat=3):
            q = tuple(tuple(s[i] if j == p[i] else 0 for j in range(3))
                      for i in range(3))
            if det3(q) == 1:
                out.append(q)
    assert len(out) == 24 and len(set(out)) == 24
    return out


def compositions(n):
    return [(a, b, n-a-b) for a in range(n+1) for b in range(n-a+1)]


def transform_monomial(exp, q):
    # Under x -> Q x, each old coordinate is a signed new coordinate.
    # A signed permutation maps each monomial to exactly one monomial.
    new_exp = [0, 0, 0]
    sign = 1
    for i, power in enumerate(exp):
        j = next(j for j in range(3) if q[i][j])
        new_exp[j] += power
        if q[i][j] < 0 and power % 2:
            sign = -sign
    return tuple(new_exp), sign


def rank_fraction(matrix):
    a = [list(map(Fraction, row)) for row in matrix]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    r = 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        v = a[r][c]
        a[r] = [x/v for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                v = a[i][c]
                a[i] = [x-v*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == m:
            break
    return r


def invariant_dimension(degree, rotations):
    basis = compositions(degree)
    index = {e: i for i, e in enumerate(basis)}
    # The Reynolds image is spanned by averaged basis vectors.
    cols = []
    for exp in basis:
        col = [Fraction(0) for _ in basis]
        for q in rotations:
            e, sign = transform_monomial(exp, q)
            col[index[e]] += Fraction(sign, len(rotations))
        cols.append(col)
    return rank_fraction([[cols[j][i] for j in range(len(cols))]
                           for i in range(len(basis))])


def main():
    g = group()
    dims = {}
    for ell in range(0, 9):
        dims[ell] = invariant_dimension(ell, g)
    harmonic = {
        ell: dims[ell] - (dims[ell-2] if ell >= 2 else 0)
        for ell in dims
    }
    assert harmonic[0] == 1
    assert [harmonic[k] for k in (1, 2, 3)] == [0, 0, 0]
    assert harmonic[4] == 1
    assert harmonic[5] == 0
    assert harmonic[6] == 1
    # Explicit octahedral degree-four invariant is harmonic:
    # H4 = x^4+y^4+z^4 - 3/5 (x^2+y^2+z^2)^2.
    # Its Laplacian is 12 r^2 - (3/5)*20 r^2 = 0.
    assert 12 - Fraction(3, 5)*20 == 0
    print("degree: invariant homogeneous dimension / invariant harmonic dimension")
    for ell in range(9):
        print(f"{ell}: {dims[ell]} / {harmonic[ell]}")
    print("PASS: octahedral first nonconstant invariant harmonic degree is 4")


if __name__ == "__main__":
    main()

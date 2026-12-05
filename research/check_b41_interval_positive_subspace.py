#!/usr/bin/env python3
"""Exact-rational sufficient B.41 positive-subspace test for interval columns.

Assumes the local quadratic lower bound q(x) >= x^T D x - |Y^T x|^2.
This is NOT an upstream certificate parser or a complete PDE verifier.
"""
from fractions import Fraction as F


def rational(x):
    if isinstance(x, bool) or not isinstance(x, (int, str, F)):
        raise ValueError("use exact integers, rational strings or Fraction")
    return F(x)


def projection_data(diagonal, basis, columns):
    """Return the exact trial Gram matrix G and entrywise residual bounds R."""

    d = list(map(rational, diagonal))
    n = len(d)
    if not n or min(d) <= 0 or len(basis) != n:
        raise ValueError("invalid pivot diagonal or basis height")
    k = len(basis[0])
    if not 1 <= k <= n or any(len(row) != k for row in basis):
        raise ValueError("invalid basis width")
    K = [list(map(rational, row)) for row in basis]
    R = []
    for col in columns:
        if len(col) != n:
            raise ValueError("invalid column height")
        intervals = []
        for pair in col:
            if len(pair) != 2:
                raise ValueError("invalid interval")
            lo, hi = map(rational, pair)
            if lo > hi:
                raise ValueError("reversed interval")
            intervals.append((lo, hi))
        row = []
        for j in range(k):
            lo = hi = F(0)
            for i, (a, b) in enumerate(intervals):
                p, q = a * K[i][j], b * K[i][j]
                lo += min(p, q)
                hi += max(p, q)
            row.append(max(abs(lo), abs(hi)))
        R.append(row)
    G = [[sum((d[h]*K[h][i]*K[h][j] for h in range(n)), F(0))
          for j in range(k)] for i in range(k)]
    return G, R


def certify(diagonal, basis, columns, weights=None):
    """Return positive exact LDL pivots for the weighted-Young lower bound.

    diagonal: strictly positive pivot lower bounds D_i
    basis: n rows of k rational coordinates (candidate subspace K)
    columns: list of n-entry columns of closed rational [lo, hi] intervals
    weights: k positive rational Young weights (default 1)
    Raises ValueError on malformed input or failure of this sufficient test.
    """
    G, R = projection_data(diagonal, basis, columns)
    k = len(G)
    w = [F(1)] * k if weights is None else list(map(rational, weights))
    if len(w) != k or min(w) <= 0:
        raise ValueError("invalid Young weights")
    # R^T R entrywise nonnegative; weighted Young bounds its quadratic
    # form on |z| by diag(rho), even when interval entries are dependent.
    rho = [sum((row[i]*sum((row[j]*w[j] for j in range(k)), F(0))
                for row in R), F(0))/w[i] for i in range(k)]
    H = [[G[i][j] - (rho[i] if i == j else 0)
          for j in range(k)] for i in range(k)]
    return positive_pivots(H)


def positive_pivots(matrix):
    """Strict SPD test for a symmetric rational matrix by Schur elimination."""
    H = [row[:] for row in matrix]
    k = len(H)
    # Symmetric Schur elimination; no floats and no pivoting required for SPD.
    pivots = []
    for j in range(k):
        p = H[j][j]
        if p <= 0:
            raise ValueError("positive-subspace sufficient test not satisfied")
        pivots.append(p)
        for a in range(j+1, k):
            for b in range(j+1, k):
                H[a][b] -= H[a][j]*H[j][b]/p
    return pivots


def main():
    # rank(Y)=2 > |B|=1 but e_2 gives a robust positive direction.
    p = certify([1, 1], [[0], [1]],
                [[[1, 1], [0, 0]], [[0, 0], ["1/3", "1/2"]]])
    assert p == [F(3, 4)]
    print("B41 interval positive-subspace example: LDL pivot =", p[0])


if __name__ == "__main__":
    main()

"""Square-root-free inertia of a signed diagonal minus a low-rank Gram.

Exact reference reduction for PR #595, including zero diagonal entries.
This is not an upstream numerical or PDE certificate.
"""
from fractions import Fraction as F

from b41_adaptive_index_cover import bounded, inertia, rational

MAX_ROWS = 128
MAX_COLS = 12


def _nullspace(rows, m):
    """Return rank and a list of exact right-kernel basis vectors."""
    a = [list(row) for row in rows]
    pivots = []
    for j in range(m):
        k = len(pivots)
        p = next((i for i in range(k, len(a)) if a[i][j]), None)
        if p is None:
            continue
        a[k], a[p] = a[p], a[k]
        t = a[k][j]
        a[k] = [bounded(v/t) for v in a[k]]
        for i in range(len(a)):
            if i != k and a[i][j]:
                t = a[i][j]
                a[i] = [bounded(x-t*y) for x, y in zip(a[i], a[k])]
        pivots.append(j)
    free = [j for j in range(m) if j not in pivots]
    basis = []
    for j in free:
        v = [F(int(i == j)) for i in range(m)]
        for k, p in enumerate(pivots):
            v[p] = -a[k][j]
        basis.append(v)
    return len(pivots), basis


def _signed_diagonal_inertia(alpha, c, weights):
    """Internal exact computation on already validated/derived factors."""
    n, m = len(alpha), len(weights)
    p0 = sum(x > 0 for x in alpha)
    n0 = sum(x < 0 for x in alpha)
    z0 = n-p0-n0
    S = [[bounded(1/weights[j]) if j == k else F(0)
          for k in range(m)] for j in range(m)]
    zero_rows = []
    for ai, row in zip(alpha, c):
        if ai == 0:
            zero_rows.append(row)
            continue
        for j in range(m):
            for k in range(j, m):
                S[j][k] = S[k][j] = bounded(
                    S[j][k]-bounded(bounded(row[j]*row[k])/ai))
    rank, basis = _nullspace(zero_rows, m)
    SB = []
    for v in basis:
        SB.append([bounded(sum((bounded(x*y) for x, y in zip(row, v)), F(0)))
                   for row in S])
    q = len(basis)
    reduced = [[F(0) for _ in range(q)] for _ in range(q)]
    for i in range(q):
        for j in range(i, q):
            reduced[i][j] = reduced[j][i] = bounded(
                sum((bounded(x*y) for x, y in zip(basis[i], SB[j])), F(0)))
    p, neg, z = inertia(reduced)
    result = (p0+rank+p-m, n0+rank+neg, z0-rank+z)
    if min(result) < 0 or sum(result) != n:
        raise ArithmeticError("inconsistent reduced inertia")
    return result


def signed_diagonal_inertia(alpha, c, weights):
    """Exact inertia of diag(alpha)-C diag(weights) C^T.

    The input may have negative and zero diagonal entries. All column
    weights are strictly positive. A zero-weight column must be removed
    by the caller after separately validating it.
    """
    n, m = len(alpha), len(weights)
    if not 1 <= n <= MAX_ROWS or not 0 <= m <= MAX_COLS:
        raise ValueError("dimension exceeds reference cap")
    if len(c) != n or any(len(row) != m for row in c):
        raise ValueError("bad rectangular dimensions")
    alpha = tuple(map(rational, alpha))
    weights = tuple(map(rational, weights))
    c = tuple(tuple(map(rational, row)) for row in c)
    if any(w <= 0 for w in weights):
        raise ValueError("weights must be strictly positive")
    return _signed_diagonal_inertia(alpha, c, weights)

#!/usr/bin/env python3
"""Bounded exact vertex oracle for the conditional B.41 lower bound."""
from fractions import Fraction as F
from itertools import product

HARD_VERTEX_CAP = 4096
HARD_WORK_CAP = 2_000_000


def rat(x):
    if isinstance(x, bool) or not isinstance(x, (int, str, F)):
        raise ValueError("exact rational required")
    return F(x)


def positive_pivots(a):
    """Strict symmetric Schur elimination on a fresh square matrix."""
    a = [row[:] for row in a]
    pivots = []
    for i in range(len(a)):
        p = a[i][i]
        if p <= 0:
            raise ValueError("nonpositive vertex pivot")
        pivots.append(p)
        for j in range(i+1, len(a)):
            for h in range(i+1, len(a)):
                a[j][h] -= a[j][i]*a[i][h]/p
    return pivots


def certify(diagonal, basis, columns, *, eta=0, max_vertices=4096):
    """Columns are n-entry [lo,hi] lists. Return exact vertex diagnostics.

    Strict success certifies q(Kz)>eta*||z||^2 for nonzero z, assuming
    q(x)>=x^T D x-||Y^T x||^2 and the given intervals cover Y.
    """
    if type(max_vertices) is not int or not 1 <= max_vertices <= HARD_VERTEX_CAP:
        raise ValueError("invalid vertex budget")
    d = list(map(rat, diagonal))
    n = len(d)
    e = rat(eta)
    if not n or min(d) <= 0 or len(basis) != n or e < 0:
        raise ValueError("invalid diagonal, basis height or margin")
    k = len(basis[0])
    if not 1 <= k <= n or any(len(row) != k for row in basis):
        raise ValueError("invalid basis width")
    K = [list(map(rat, row)) for row in basis]
    lower, upper, active = [], [], []
    for j, col in enumerate(columns):
        if len(col) != n:
            raise ValueError("invalid column height")
        lower.append([])
        upper.append([])
        for i, pair in enumerate(col):
            if len(pair) != 2:
                raise ValueError("invalid interval")
            lo, hi = map(rat, pair)
            if lo > hi:
                raise ValueError("reversed interval")
            lower[j].append(lo)
            upper[j].append(hi)
            if lo != hi:
                active.append((j, i))
                if len(active) > max_vertices.bit_length()-1:
                    raise ValueError("vertex budget exceeded")
    count = 1 << len(active)
    m = len(lower)
    if count > max_vertices:
        raise ValueError("vertex budget exceeded")
    if count*(n*k*k + m*n*k + m*k*k + k*k*k + 1) > HARD_WORK_CAP:
        raise ValueError("arithmetic work budget exceeded")
    G = [[sum((d[h]*K[h][i]*K[h][j] for h in range(n)), F(0))
          - (e if i == j else 0) for j in range(k)] for i in range(k)]
    worst = None
    for bits in product((0, 1), repeat=len(active)):
        Y = [row[:] for row in lower]
        for bit, (j, i) in zip(bits, active):
            if bit:
                Y[j][i] = upper[j][i]
        Z = [[sum((col[h]*K[h][i] for h in range(n)), F(0))
              for i in range(k)] for col in Y]
        H = [[G[i][j] - sum((row[i]*row[j] for row in Z), F(0))
              for j in range(k)] for i in range(k)]
        p = min(positive_pivots(H))
        worst = p if worst is None else min(worst, p)
    return {"dimension": k, "vertices": count, "eta": e,
            "min_pivot_diagnostic": worst}

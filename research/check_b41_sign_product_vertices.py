#!/usr/bin/env python3
"""Exact B.41 sign-product vertex oracle for independent interval boxes."""
from fractions import Fraction as F
from itertools import product

from check_b41_box_vertex_positivity import (
    HARD_VERTEX_CAP, HARD_WORK_CAP, rat, positive_pivots,
)


def certify(diagonal, basis, columns, *, eta=0, max_vertices=4096):
    """Same lower-form guarantee as the full vertex oracle.

    Each column is a list of [lo,hi] intervals; no floating point.
    Return the number of distinct sign-product corners checked.
    A budget failure is inconclusive; pivots are diagnostic only.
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
    m = len(columns)
    per_vertex = n*k*k + m*n*k + m*k*k + k*k*k + 1
    if per_vertex > HARD_WORK_CAP:
        raise ValueError("arithmetic work budget exceeded")
    K = [list(map(rat, row)) for row in basis]
    C, R, edges = [], [], []
    parent = {}
    rank = {}

    def root(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def join(a, b):
        for v in (a, b):
            if v not in parent:
                parent[v] = v
                rank[v] = 0
        a, b = root(a), root(b)
        if a != b:
            if rank[a] < rank[b]:
                a, b = b, a
            parent[b] = a
            if rank[a] == rank[b]:
                rank[a] += 1

    for j, col in enumerate(columns):
        if len(col) != n:
            raise ValueError("invalid column height")
        C.append([])
        R.append([])
        for i, pair in enumerate(col):
            if len(pair) != 2:
                raise ValueError("invalid interval")
            lo, hi = map(rat, pair)
            if lo > hi:
                raise ValueError("reversed interval")
            C[j].append((lo+hi)/2)
            R[j].append((hi-lo)/2)
            if hi != lo:
                edges.append((j, i))
                join(i, n+j)
    # One representative sign is fixed per connected component.
    components = {root(a) for a in parent}
    free = sorted(set(parent) - components)
    if len(free) > max_vertices.bit_length()-1:
        raise ValueError("vertex budget exceeded")
    count = 1 << len(free)
    if count*per_vertex > HARD_WORK_CAP:
        raise ValueError("arithmetic work budget exceeded")

    G = [[sum((d[h]*K[h][i]*K[h][j] for h in range(n)), F(0))
          - (e if i == j else 0) for j in range(k)] for i in range(k)]
    worst = None
    for bits in product((-1, 1), repeat=len(free)):
        signs = dict.fromkeys(components, 1)
        signs.update(zip(free, bits))
        Y = [col[:] for col in C]
        for j, i in edges:
            Y[j][i] += R[j][i]*signs[i]*signs[n+j]
        Z = [[sum((col[h]*K[h][i] for h in range(n)), F(0))
              for i in range(k)] for col in Y]
        H = [[G[i][j] - sum((row[i]*row[j] for row in Z), F(0))
              for j in range(k)] for i in range(k)]
        p = min(positive_pivots(H))
        worst = p if worst is None else min(worst, p)
    return {"dimension": k, "vertices": count, "eta": e,
            "uncertain_entries": len(edges),
            "active_graph_vertices": len(parent),
            "connected_components": len(components),
            "min_pivot_diagnostic": worst}

"""Exact B.41 symmetric orthant reduction via dual graph switching."""
from fractions import Fraction as F
from itertools import product


def components(n, edges):
    parent = list(range(n))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for i, j in edges:
        a, b = root(i), root(j)
        if a != b:
            parent[b] = a
    return [root(i) for i in range(n)]


def edges(A):
    return [(i, j) for i in range(len(A)) for j in range(i) if A[i][j]]


def spd(A):
    """Positive definiteness by exact symmetric elimination."""
    a = [list(map(F, row)) for row in A]
    for i in range(len(a)):
        p = a[i][i]
        if p <= 0:
            return False
        for j in range(i + 1, len(a)):
            for k in range(i + 1, len(a)):
                a[j][k] -= a[j][i] * a[i][k] / p
    return True


def validate(G, B):
    n = len(G)
    if not n or len(B) != n:
        raise ValueError("nonempty equally sized matrices required")
    for A in (G, B):
        if any(len(r) != n for r in A):
            raise ValueError("square matrices required")
        if any(isinstance(x, (float, bool)) for r in A for x in r):
            raise ValueError("exact rational entries required")
        if any(F(A[i][j]) != F(A[j][i]) for i in range(n) for j in range(i)):
            raise ValueError("symmetric matrices required")
    return [[F(x) for x in r] for r in G], [[F(x) for x in r] for r in B]


def check(G, B, cap=256):
    """Return (positive/negative/inconclusive, planned block test count).
    Checks all sign matrices for symmetric G,B; for B.41 require parent hypotheses.
    """
    G, B = validate(G, B)
    if type(cap) is not int or cap < 1:
        raise ValueError("positive integer cap required")
    n = len(G)
    ge, be = edges(G), edges(B)
    gc, bc, uc = (components(n, e) for e in (ge, be, ge + be))
    blocks = []
    for u in sorted(set(uc)):
        J = [i for i in range(n) if uc[i] == u]
        # G and B vertices have disjoint IDs even for the same label.
        forest = []
        free = []
        for i in J:
            a, b = gc[i], n + bc[i]
            labels = components(2*n, forest)
            if labels[a] == labels[b]:
                free.append(i)
            else:
                forest.append((a, b))
        blocks.append((J, free))
    planned = sum(1 << len(free) for J, free in blocks)
    if planned > cap:
        return "inconclusive", planned
    for J, free in blocks:
        for signs in product((-1, 1), repeat=len(free)):
            S = dict(zip(free, signs))
            H = [[G[i][j] - S.get(i, 1)*S.get(j, 1)*B[i][j]
                  for j in J] for i in J]
            if not spd(H):
                return "negative", planned
    return "positive", planned


def full(G, B):
    n = len(G)
    return all(spd([[G[i][j] - s[i]*s[j]*B[i][j] for j in range(n)]
                    for i in range(n)])
               for s in product((-1, 1), repeat=n))

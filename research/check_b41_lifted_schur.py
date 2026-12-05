"""Exact small reference checker for the B.41 lifted Schur lemma."""
from fractions import Fraction as F

MAX_DIM = 64

def exact(x):
    if type(x) not in (int, F):
        raise ValueError("exact rational required")
    return F(x)

def matrix(x, n, m):
    if len(x) != n or any(len(row) != m for row in x):
        raise ValueError("shape")
    return [[exact(v) for v in row] for row in x]

def spd(a):
    n = len(a)
    a = [row[:] for row in a]
    if any(len(row) != n for row in a):
        raise ValueError("shape")
    if any(a[i][j] != a[j][i] for i in range(n) for j in range(n)):
        return False
    for p in range(n):
        d = a[p][p]
        if d <= 0:
            return False
        for i in range(p+1, n):
            for j in range(p+1, n):
                a[i][j] -= a[i][p] * a[p][j] / d
    return True

def certificate(d, k_basis, c, r, a, eta=0, required=1):
    """Return (M, W diagonal) on success; raise ValueError on rejection.

    Assumes H >= diag(d) - YY^T and sound independent box enclosures.
    All matrices use rows, with C/R/A of shape n*m and K of shape n*k.
    """
    n = len(d)
    if not 1 <= n <= MAX_DIM or len(k_basis) != n or len(c) != n:
        raise ValueError("dimension")
    k, m = len(k_basis[0]), len(c[0])
    if (type(required) is not int or not 1 <= required <= k <= n
            or not 1 <= m <= MAX_DIM):
        raise ValueError("dimension")
    d = list(map(exact, d))
    eta = exact(eta)
    if min(d) <= 0 or eta < 0:
        raise ValueError("diagonal or margin")
    K = matrix(k_basis, n, k)
    C, R, A = (matrix(x, n, m) for x in (c, r, a))
    w = [F(1)] * m
    alpha = [F(0)] * n
    for i in range(n):
        for j in range(m):
            if R[i][j] < 0:
                raise ValueError("negative radius")
            if R[i][j] == 0:
                if A[i][j] != 0:
                    raise ValueError("nonzero multiplier on fixed entry")
                continue
            if A[i][j] <= 0:
                raise ValueError("nonpositive multiplier")
            alpha[i] += A[i][j]
            w[j] -= R[i][j]**2 / A[i][j]
    if min(w) <= 0:
        raise ValueError("nonpositive W")
    B = [[sum(C[i][j]*K[i][p] for i in range(n))
          for p in range(k)] for j in range(m)]
    M = [[sum((d[i]-alpha[i])*K[i][p]*K[i][q] for i in range(n))
          -sum(B[j][p]*B[j][q]/w[j] for j in range(m))
          for q in range(k)] for p in range(k)]
    S = [[M[p][q]-(eta if p==q else 0) for q in range(k)]
         for p in range(k)]
    if not spd(S):
        raise ValueError("nonpositive residual")
    return M, w

"""Exact interval Schur-inertia refinement of the B.41 sign-count test."""
from fractions import Fraction as F
from b41_descartes_index import (
    MAX_COLS, ZERO, add, neg, mul, square, scale, isum, rat,
    coeff_intervals, upper_nonnegative_roots, gram_shift_intervals,
)


def div(a, b):
    lo, hi = b
    if lo <= 0 <= hi:
        raise ValueError("noninvertible interval pivot")
    return mul(a, (1/hi, 1/lo))


def symmetric_residual(A, I, P_inv):
    """Enclose the Schur complement; preserve exact symmetric pairing."""
    R = [j for j in range(len(A)) if j not in I]
    S = [[ZERO for _ in R] for _ in R]
    for j, r in enumerate(R):
        for k in range(j, len(R)):
            s = R[k]
            terms = []
            for h, u in enumerate(I):
                for l, v in enumerate(I):
                    prod = (square(A[r][u]) if r == s and u == v
                            else mul(A[r][u], A[s][v]))
                    terms.append(mul(prod, P_inv[h][l]))
            S[j][k] = S[k][j] = add(A[r][s], neg(isum(terms)))
    return S


def _bound(A):
    neg_count = pos_count = 0
    pivots = []
    while A:
        m = len(A)
        i = next((j for j in range(m)
                  if A[j][j][0] > 0 or A[j][j][1] < 0), None)
        if i is not None:
            p = A[i][i]
            is_neg = p[1] < 0
            neg_count += int(is_neg)
            pos_count += int(not is_neg)
            pivots.append("negative-1" if is_neg else "positive-1")
            A = symmetric_residual(A, [i], [[div((F(1), F(1)), p)]])
            continue
        pair = None
        for i in range(m):
            for j in range(i+1,m):
                a,b,d = A[i][i],A[i][j],A[j][j]
                det = add(mul(a,d), neg(square(b)))
                if det[1] < 0:
                    pair = i,j,a,b,d,det
                    break
            if pair is not None:
                break
        if pair is None:
            break
        i,j,a,b,d,det = pair
        inv = [[div(d,det),div(neg(b),det)],
               [div(neg(b),det),div(a,det)]]
        A = symmetric_residual(A, [i,j], inv)
        neg_count += 1
        pos_count += 1
        pivots.append("indefinite-2")
    unresolved = upper_nonnegative_roots(coeff_intervals(A))
    return {"bad_index_upper": neg_count + unresolved,
            "strict_negative_pivots": neg_count,
            "strict_positive_pivots": pos_count,
            "remaining_dimension": len(A),
            "remaining_bad_upper": unresolved,
            "pivots": pivots}


def bound_shift_matrix(matrix):
    """Standalone symmetric interval-matrix input; count eigenvalues <= 0."""
    m = len(matrix)
    if m > MAX_COLS or any(len(row) != m for row in matrix):
        raise ValueError("invalid matrix dimension")
    A = []
    for row in matrix:
        out = []
        for pair in row:
            if len(pair) != 2:
                raise ValueError("interval needs two endpoints")
            lo, hi = map(rat,pair)
            if lo > hi:
                raise ValueError("reversed interval")
            out.append((lo,hi))
        A.append(out)
    if any(A[i][j] != A[j][i] for i in range(m) for j in range(m)):
        raise ValueError("symmetric interval matrix required")
    return _bound(A)


def certify(diagonal, box, b, tau):
    """Same B.41 form and strict margin as b41_descartes_index.certify."""
    if type(b) is not int or not 0 <= b < len(diagonal):
        raise ValueError("invalid index")
    C = gram_shift_intervals(diagonal, box, tau)
    raw = upper_nonnegative_roots(coeff_intervals(C))
    result = _bound(C)
    result["schur_bad_upper"] = result["bad_index_upper"]
    result["direct_bad_upper"] = raw
    result["bad_index_upper"] = min(raw, result["bad_index_upper"])
    result["pass"] = result["bad_index_upper"] <= b
    return result

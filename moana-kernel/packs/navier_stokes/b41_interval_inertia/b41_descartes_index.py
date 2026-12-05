"""Exact rational coefficient-sign upper bound for B.41 positive index.

Reference diagnostic only; not the unpublished Appendix B certificate.
All arithmetic uses fractions; a failed sufficient test is inconclusive.
"""
from fractions import Fraction as F
import re

MAX_ROWS, MAX_COLS, MAX_BITS = 16, 6, 128
ZERO = (F(0), F(0))
ONE = (F(1), F(1))


def rat(x):
    if type(x) not in (int, str, F):
        raise ValueError("exact rational required")
    if isinstance(x, str) and (len(x) > 160 or not re.fullmatch(r"[+-]?[0-9]+(?:/[1-9][0-9]*)?", x)):
        raise ValueError("expected bounded integer or fraction syntax")
    q = F(x)
    if max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > MAX_BITS:
        raise ValueError("rational bit budget")
    return q


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def neg(a):
    return -a[1], -a[0]


def mul(a, b):
    vals = [x*y for x in a for y in b]
    return min(vals), max(vals)


def square(a):
    lo, hi = a
    return (F(0) if lo <= 0 <= hi else min(lo*lo, hi*hi),
            max(lo*lo, hi*hi))


def scale(a, q):
    return mul(a, (q, q))


def isum(values):
    s = ZERO
    for a in values:
        s = add(s, a)
    return s


def matmul(A, B):
    m = len(A)
    return [[isum(mul(A[i][k], B[k][j]) for k in range(m))
             for j in range(m)] for i in range(m)]


def coeff_intervals(C):
    """Intervals enclosing coefficients of det(t I + C), descending."""
    m = len(C)
    traces = [ZERO]
    power = C
    for k in range(1, m+1):
        traces.append(isum(power[i][i] for i in range(m)))
        if k < m:
            power = matmul(power, C)
    e = [ONE]
    for k in range(1, m+1):
        e.append(scale(isum(
            mul(e[k-j], traces[j]) if j % 2 else
            neg(mul(e[k-j], traces[j])) for j in range(1, k+1)),
            F(1, k)))
    return e


def upper_nonnegative_roots(coeffs):
    """Max Descartes variation plus trailing zeros over possible signs.

    Leading coefficient is strictly positive. Trailing zeros count roots
    at zero with multiplicity. Zero internal coefficients are ignored.
    """
    if not coeffs or coeffs[0][0] <= 0:
        raise ValueError("positive leading coefficient required")
    states = {(1, 0): 0}
    for lo, hi in coeffs[1:]:
        if lo > hi:
            raise ValueError("reversed coefficient interval")
        opts = ([-1] if lo < 0 else []) + ([0] if lo <= 0 <= hi else []) + ([1] if hi > 0 else [])
        nxt = {}
        for (last, trailing), v in states.items():
            for s in opts:
                key = (last, trailing+1) if s == 0 else (s, 0)
                val = v + int(s != 0 and s != last)
                nxt[key] = max(nxt.get(key, -1), val)
        states = nxt
    return max(v+trailing for (_, trailing), v in states.items())


def gram_shift_intervals(diagonal, box, tau):
    """Enclose tau I - Y^T D^-1 Y with validated rational endpoints."""
    n = len(diagonal)
    if not 1 <= n <= MAX_ROWS or len(box) != n:
        raise ValueError("invalid row count")
    m = len(box[0])
    if not 0 <= m <= MAX_COLS or any(len(row) != m for row in box):
        raise ValueError("invalid column count")
    d = [rat(x) for x in diagonal]
    tau = rat(tau)
    if any(x <= 0 for x in d) or not 0 < tau <= 1:
        raise ValueError("invalid diagonal or threshold")
    Y = []
    for row in box:
        out = []
        for pair in row:
            if len(pair) != 2:
                raise ValueError("interval needs two endpoints")
            lo, hi = map(rat, pair)
            if lo > hi:
                raise ValueError("reversed interval")
            out.append((lo, hi))
        Y.append(out)
    # Nonzero spectra of YY^T in D metric and Y^T D^-1 Y agree.
    C = [[ZERO for _ in range(m)] for _ in range(m)]
    for j in range(m):
        for k in range(j, m):
            a = isum(scale(square(Y[i][j]) if j == k else mul(Y[i][j], Y[i][k]), 1/d[i])
                     for i in range(n))
            C[j][k] = C[k][j] = add((tau, tau) if j == k else ZERO, neg(a))
    return C


def certify(diagonal, box, b, tau):
    """H >= D - Y Y^T, D positive diagonal, Y in rational interval box.

    If pass, each realization has a subspace of dimension n-b on which
    x^T H x > (1-tau) x^T D x. The subspace can depend on realization.
    """
    if type(b) is not int or not 0 <= b < len(diagonal):
        raise ValueError("invalid index")
    C = gram_shift_intervals(diagonal, box, tau)
    coeffs = coeff_intervals(C)
    bound = upper_nonnegative_roots(coeffs)
    return {"pass": bound <= b, "bad_index_upper": bound,
            "coefficient_intervals": coeffs}

"""Exact rational interval spectral-moment bound for normalized B.41.

Standalone sufficient positive-index test, not the upstream certificate.
No floating-point arithmetic. Bounded arithmetic-operation estimate only.
"""
from fractions import Fraction as F

MAX_OPS = 250_000
MAX_POWER = 8


def rational(x):
    if type(x) not in (int, str, F):
        raise ValueError("expected an exact rational")
    return F(x)


def product_interval(x, y):
    values = [a*b for a in x for b in y]
    return min(values), max(values)


def square_interval(x):
    a, b = x
    return (F(0) if a <= 0 <= b else min(a*a, b*b), max(a*a, b*b))


def matmul(a, b):
    n = len(a)
    return [[sum((a[i][k]*b[k][j] for k in range(n)), F(0))
             for j in range(n)] for i in range(n)]


def trace_power(a, p):
    if not a:
        return F(0)
    power = a
    for _ in range(1, p):
        power = matmul(power, a)
    return sum((power[j][j] for j in range(len(a))), F(0))


def certify(diagonal, box, b, p, delta):
    """Return exact upper moment, strict threshold and sufficient pass flag.

    box[i][j] = (lower, upper) for the unknown real Y_ij.
    D is a certified positive diagonal lower bound. b=n-a is the
    allowed nonpositive/low-margin index. Requires 0 < delta < 1.
    A pass asserts existence of a dimension >= n-b subspace for EACH
    realization, not a single subspace shared across all realizations.
    A refusal/failure is inconclusive about the underlying form.
    """
    n = len(diagonal)
    if not n or len(box) != n or type(b) is not int or not 0 <= b < n:
        raise ValueError("invalid dimensions or index")
    if type(p) is not int or not 1 <= p <= MAX_POWER:
        raise ValueError("invalid moment order")
    m = len(box[0])
    if any(len(row) != m for row in box):
        raise ValueError("ragged box")
    if n*(m+1) + 4*n*m*m + (p-1)*m**3 > MAX_OPS:
        raise ValueError("arithmetic work budget exceeded")
    d = [rational(x) for x in diagonal]
    delta = rational(delta)
    if any(x <= 0 for x in d) or not 0 < delta < 1:
        raise ValueError("nonpositive diagonal or invalid margin")
    intervals = []
    for row in box:
        current = []
        for pair in row:
            if len(pair) != 2:
                raise ValueError("interval needs two endpoints")
            lo, hi = map(rational, pair)
            if lo > hi:
                raise ValueError("reversed interval")
            current.append((lo, hi))
        intervals.append(current)
    # Exact enclosing intervals for B=Y^T D^{-1}Y.
    # Crucially, signed row sums are taken BEFORE absolute bounds.
    majorant = [[F(0) for _ in range(m)] for _ in range(m)]
    for j in range(m):
        for k in range(j, m):
            lo = hi = F(0)
            for i in range(n):
                a, z = intervals[i][j], intervals[i][k]
                l, h = square_interval(a) if j == k else product_interval(a, z)
                lo += l/d[i]
                hi += h/d[i]
            majorant[j][k] = majorant[k][j] = max(abs(lo), abs(hi))
    upper = trace_power(majorant, p)
    threshold = (b+1)*(1-delta)**p
    return {"upper": upper, "threshold": threshold, "pass": upper < threshold}

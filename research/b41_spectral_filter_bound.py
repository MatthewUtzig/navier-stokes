"""Exact rational polynomial-filter certificate for normalized B.41."""
from fractions import Fraction as F
from b41_spectral_moment_bound import rational, product_interval, square_interval

MAX_ROOTS = 4
MAX_OPS = 250_000


def interval_dot(a, b):
    lo = hi = F(0)
    for x, y in zip(a, b):
        l, h = product_interval(x, y)
        lo += l
        hi += h
    return lo, hi


def certify_filtered(diagonal, box, b, roots, delta):
    """Sufficient positive index for every realization of Y, not common S.

    Filter polynomial f(t) = t * product((t-r)^2 for r in roots).
    Require all roots in [0, 1-delta) and 0 < delta < 1.
    Returns exact upper bound, threshold and strict pass flag.
    """
    n = len(diagonal)
    if not n or len(box) != n or type(b) is not int or not 0 <= b < n:
        raise ValueError("invalid dimensions or index")
    m = len(box[0])
    if any(len(row) != m for row in box):
        raise ValueError("ragged box")
    if not 1 <= len(roots) <= MAX_ROOTS:
        raise ValueError("invalid filter degree")
    if n*(m+1) + 4*(1+len(roots))*n*m*m > MAX_OPS:
        raise ValueError("arithmetic work budget exceeded")
    d = [rational(x) for x in diagonal]
    delta = rational(delta)
    theta = 1-delta
    roots = [rational(r) for r in roots]
    if any(x <= 0 for x in d) or not 0 < delta < 1:
        raise ValueError("invalid diagonal or margin")
    if any(not 0 <= r < theta for r in roots):
        raise ValueError("root outside allowed range")
    y = []
    for row in box:
        current = []
        for pair in row:
            if len(pair) != 2:
                raise ValueError("interval needs two endpoints")
            lo, hi = map(rational, pair)
            if lo > hi:
                raise ValueError("reversed interval")
            current.append((lo, hi))
        y.append(current)
    gram = [[(F(0),F(0)) for _ in range(m)] for _ in range(m)]
    for j in range(m):
        for k in range(j,m):
            lo = hi = F(0)
            for i in range(n):
                l,h = (square_interval(y[i][j]) if j == k
                       else product_interval(y[i][j],y[i][k]))
                lo += l/d[i]
                hi += h/d[i]
            gram[j][k] = gram[k][j] = (lo,hi)
    # W encloses Y * product(B-r I), where B=Y^T D^-1 Y.
    w = y
    threshold = (b+1)*theta
    for r in roots:
        cols = [[(gram[k][j][0]-(r if k == j else 0),
                  gram[k][j][1]-(r if k == j else 0))
                 for k in range(m)] for j in range(m)]
        w = [[interval_dot(row,col) for col in cols] for row in w]
        threshold *= (theta-r)**2
    upper = sum((square_interval(w[i][j])[1]/d[i]
                 for i in range(n) for j in range(m)),F(0))
    return {"upper":upper,"threshold":threshold,"pass":upper<threshold}

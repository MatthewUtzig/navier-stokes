"""Bounded exact-rational adaptive positive-index receipt for B.41.

Standalone sufficient checker, not an upstream certificate verifier.
No floating point, external dependencies, worker dispatch or filesystem writes.
"""
from fractions import Fraction as F

MAX_DIM = 12
MAX_NODES = 511
MAX_DEPTH = 24
INPUT_BITS = 128
WORK_BITS = 4096


def rational(x):
    if type(x) not in (int, F):
        raise ValueError("expected exact int or Fraction")
    x = F(x)
    if max(abs(x.numerator).bit_length(), x.denominator.bit_length()) > INPUT_BITS:
        raise ValueError("input rational exceeds bit budget")
    return x


def bounded(x):
    if max(abs(x.numerator).bit_length(), x.denominator.bit_length()) > WORK_BITS:
        raise ArithmeticError("intermediate rational exceeds bit budget")
    return x


def normalize(d, y, tau, b):
    n = len(d)
    if not 1 <= n <= MAX_DIM or len(y) != n:
        raise ValueError("bad row dimension")
    m = len(y[0])
    if m > MAX_DIM or any(len(row) != m for row in y):
        raise ValueError("bad column dimension")
    d = tuple(map(rational, d))
    tau = rational(tau)
    if any(x <= 0 for x in d) or not 0 < tau <= 1:
        raise ValueError("invalid diagonal or threshold")
    if type(b) is not int or not 0 <= b < n:
        raise ValueError("invalid index budget")
    out = []
    for row in y:
        vals = []
        for entry in row:
            lo, hi = map(rational, entry)
            if lo > hi:
                raise ValueError("reversed interval")
            vals.append((lo, hi))
        out.append(tuple(vals))
    return d, tuple(out), tau, b


def product_range(a, b):
    p = tuple(x * y for x in a for y in b)
    return min(p), max(p)


def square_range(a):
    lo, hi = a
    return (F(0) if lo <= 0 <= hi else min(lo*lo, hi*hi),
            max(lo*lo, hi*hi))


def lower_matrix(d, y, tau):
    """Return a rational Loewner lower bound for tau D - Y Y^T."""
    n, m = len(d), len(y[0])
    center = [[F(0) for _ in d] for _ in d]
    radius = [[F(0) for _ in d] for _ in d]
    for i in range(n):
        for j in range(i, n):
            p = [square_range(y[i][k]) if i == j else
                 product_range(y[i][k], y[j][k]) for k in range(m)]
            base = tau*d[i] if i == j else F(0)
            lo = bounded(base - sum((v[1] for v in p), F(0)))
            hi = bounded(base - sum((v[0] for v in p), F(0)))
            center[i][j] = center[j][i] = bounded((lo+hi)/2)
            radius[i][j] = radius[j][i] = bounded((hi-lo)/2)
    for i in range(n):
        center[i][i] = bounded(center[i][i] - sum(radius[i], F(0)))
    return center


def inertia(a):
    """Exact (positive, negative, zero) index via symmetric congruence."""
    if (any(len(row) != len(a) for row in a) or
            any(type(x) not in (int, F) for row in a for x in row) or
            any(a[i][j] != a[j][i] for i in range(len(a)) for j in range(i))):
        raise ValueError("expected exact symmetric matrix")
    a = [[bounded(F(x)) for x in row] for row in a]
    positive = negative = zero = 0
    while a:
        n = len(a)
        p = next((i for i in range(n) if a[i][i] != 0), None)
        if p is not None:
            t = a[p][p]
            positive += int(t > 0)
            negative += int(t < 0)
            rest = [i for i in range(n) if i != p]
            a = [[bounded(a[i][j] - a[i][p]*a[j][p]/t)
                  for j in rest] for i in rest]
        else:
            pair = next(((i, j) for i in range(n)
                         for j in range(i+1, n) if a[i][j]), None)
            if pair is None:
                zero += n
                break
            i, j = pair
            t = a[i][j]
            positive += 1
            negative += 1
            rest = [k for k in range(n) if k not in pair]
            a = [[bounded(a[k][l] -
                          (a[k][i]*a[l][j]+a[k][j]*a[l][i])/t)
                  for l in rest] for k in rest]
    return positive, negative, zero


def split(y):
    """Longest-side bisection; ties use lexicographic entry order."""
    entries = [(i, j) for i, row in enumerate(y) for j in range(len(row))]
    if not entries:
        return None
    i, j = max(entries, key=lambda p: y[p[0]][p[1]][1]-y[p[0]][p[1]][0])
    lo, hi = y[i][j]
    if lo == hi:
        return None
    mid = bounded((lo+hi)/2)
    result = []
    for interval in ((lo, mid), (mid, hi)):
        rows = list(y)
        row = list(rows[i])
        row[j] = interval
        rows[i] = tuple(row)
        result.append(tuple(rows))
    return tuple(result)


def certify(d, y, tau, b, max_nodes=MAX_NODES, max_depth=MAX_DEPTH):
    """Search a finite cover. Nonacceptance means INCONCLUSIVE."""
    d, y, tau, b = normalize(d, y, tau, b)
    if (type(max_nodes) is not int or not 1 <= max_nodes <= MAX_NODES or
            type(max_depth) is not int or not 0 <= max_depth <= MAX_DEPTH):
        raise ValueError("invalid search budget")
    stack = [("", y)]
    leaves = []
    nodes = depth = 0
    status = "INCONCLUSIVE"
    try:
        while stack and nodes < max_nodes:
            path, box = stack.pop()
            nodes += 1
            depth = max(depth, len(path))
            if inertia(lower_matrix(d, box, tau))[0] >= len(d)-b:
                leaves.append(path)
                continue
            if len(path) == max_depth:
                break
            children = split(box)
            if children is None:
                break
            stack.extend(((path+"1", children[1]), (path+"0", children[0])))
        else:
            if not stack:
                status = "CERTIFIED"
    except ArithmeticError:
        pass
    return {"status": status, "nodes": nodes, "depth": depth,
            "leaves": tuple(leaves) if status == "CERTIFIED" else ()}


def verify_cover(d, y, tau, b, leaves):
    """Replay a complete binary partition and verify every leaf."""
    d, y, tau, b = normalize(d, y, tau, b)
    if not isinstance(leaves, (list, tuple)) or not 1 <= len(leaves) <= MAX_NODES:
        return False
    if any(type(p) is not str or len(p) > MAX_DEPTH or
           set(p)-{"0", "1"} for p in leaves):
        return False
    leaf_set = set(leaves)
    if len(leaf_set) != len(leaves):
        return False
    prefixes = {p[:k] for p in leaf_set for k in range(len(p))}
    if leaf_set & prefixes or len(prefixes)+len(leaf_set) > MAX_NODES:
        return False
    stack = [("", y)]
    seen = set()
    try:
        while stack:
            path, box = stack.pop()
            if path in leaf_set:
                if inertia(lower_matrix(d, box, tau))[0] < len(d)-b:
                    return False
                seen.add(path)
            elif path in prefixes:
                children = split(box)
                if children is None:
                    return False
                stack.extend(((path+"1", children[1]), (path+"0", children[0])))
            else:
                return False  # uncovered sibling
    except ArithmeticError:
        return False
    return seen == leaf_set

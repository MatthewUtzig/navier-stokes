#!/usr/bin/env python3
"""Bounded exact rational Bernstein certificate on the normalized unit square.

CERTIFIED means P >= threshold everywhere on the square.
COUNTEREXAMPLE means an exact point has P < threshold.
INCONCLUSIVE never authorizes a certificate. No upstream mapping is asserted.
"""
from fractions import Fraction as F
from math import comb
import json
import sys

SCHEMA = "navier_stokes.bernstein_cell_bound.v1"
MAX_BYTES = 65536
MAX_DEGREE = 12
MAX_DEPTH = 8
MAX_CELLS = 1024


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def rat(s):
    require(type(s) is str and 0 < len(s) <= 96, "invalid rational")
    v = F(s)
    require(str(v) == s, "noncanonical rational")
    return v


def unique_keys(pairs):
    d = {}
    for k, v in pairs:
        require(k not in d, "duplicate JSON key")
        d[k] = v
    return d


def parse(data):
    require(type(data) is dict and set(data) ==
            {"schema", "terms", "threshold", "max_depth", "max_cells"},
            "unexpected or missing fields")
    require(data["schema"] == SCHEMA, "unknown schema")
    depth, cells = data["max_depth"], data["max_cells"]
    require(type(depth) is int and 0 <= depth <= MAX_DEPTH, "invalid depth")
    require(type(cells) is int and 1 <= cells <= MAX_CELLS, "invalid cell cap")
    terms = data["terms"]
    require(type(terms) is list and len(terms) <= (MAX_DEGREE+1)**2,
            "invalid terms")
    p = {}
    for term in terms:
        require(type(term) is list and len(term) == 3, "invalid term")
        i, j, c = term
        require(type(i) is int and type(j) is int and
                0 <= i <= MAX_DEGREE and 0 <= j <= MAX_DEGREE, "invalid exponent")
        require((i, j) not in p, "duplicate exponent")
        p[i, j] = rat(c)
    return p, rat(data["threshold"]), depth, cells


def power_to_bernstein(p):
    m = max((i for i, j in p), default=0)
    n = max((j for i, j in p), default=0)
    return tuple(tuple(sum((c * F(comb(r, i), comb(m, i)) *
                            F(comb(s, j), comb(n, j))
                            for (i, j), c in p.items() if i <= r and j <= s),
                           F(0)) for s in range(n+1)) for r in range(m+1))


def split_curve(v):
    """De Casteljau at 1/2, preserving degree even for constants."""
    left, right = [v[0]], [v[-1]]
    while len(v) > 1:
        v = tuple((a+b)/2 for a, b in zip(v, v[1:]))
        left.append(v[0])
        right.append(v[-1])
    return tuple(left), tuple(reversed(right))


def split_y(b):
    pairs = [split_curve(row) for row in b]
    return tuple(p[0] for p in pairs), tuple(p[1] for p in pairs)


def transpose(b):
    return tuple(zip(*b))


def split_x(b):
    l, r = split_y(transpose(b))
    return transpose(l), transpose(r)


def evaluate(p, x, y):
    return sum((c*x**i*y**j for (i, j), c in p.items()), F(0))


def verify(data):
    p, threshold, depth_cap, cell_cap = parse(data)
    root = power_to_bernstein(p)
    todo = [(root, 0, F(0), F(0), F(1))]
    visited, leaves, unknown = 0, 0, 0
    lower = None
    base = {"upstream_mapping_verified": False,
            "full_certificate_verified": False}
    while todo and visited < cell_cap:
        b, d, x, y, h = todo.pop()
        visited += 1
        lo = min(min(row) for row in b)
        if lo >= threshold:
            lower = lo if lower is None else min(lo, lower)
            leaves += 1
            continue
        for i, xx in ((0, x), (-1, x+h)):
            for j, yy in ((0, y), (-1, y+h)):
                if b[i][j] < threshold:
                    value = evaluate(p, xx, yy)
                    require(value == b[i][j], "corner invariant failed")
                    return dict(base, status="COUNTEREXAMPLE", visited=visited,
                                point=[str(xx), str(yy)], value=str(value))
        if d == depth_cap:
            unknown += 1
            continue
        a, c = split_x(b)
        ll, lu = split_y(a)
        rl, ru = split_y(c)
        k = h/2
        todo.extend([(ru,d+1,x+k,y+k,k), (rl,d+1,x+k,y,k),
                     (lu,d+1,x,y+k,k), (ll,d+1,x,y,k)])
    if todo or unknown:
        return dict(base, status="INCONCLUSIVE", visited=visited,
                    certified_leaves=leaves, unresolved_cells=unknown+len(todo))
    return dict(base, status="CERTIFIED", visited=visited,
                certified_leaves=leaves, lower_bound=str(lower))


def load(path):
    with open(path, "rb") as f:
        raw = f.read(MAX_BYTES+1)
    require(len(raw) <= MAX_BYTES, "input byte cap exceeded")
    return json.loads(raw, object_pairs_hook=unique_keys)


def main():
    try:
        require(len(sys.argv) == 2, "usage: checker certificate.json")
        result = verify(load(sys.argv[1]))
        print(json.dumps(result, sort_keys=True))
        return 0 if result["status"] == "CERTIFIED" else 1
    except (ValueError, ZeroDivisionError, OSError, RecursionError) as e:
        print(json.dumps({"status": "REJECTED", "reason": str(e),
                          "full_certificate_verified": False}))
        return 2


if __name__ == "__main__":
    sys.exit(main())

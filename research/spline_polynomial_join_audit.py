#!/usr/bin/env python3
"""Exact real-rational subset of the Lean IsJoinedScalar predicate.

Global chart monomials c*t**i*x**j; each half has its own x mesh.
This validates the normalized coefficients, NOT upstream certificate provenance.
"""
from fractions import Fraction as F
import json
import math
import sys
from pathlib import Path

SCHEMA = "navier_stokes.spline_polynomial_joins.v1"
MAX_BYTES = 2**20
MAX_DEGREE = 32
MAX_CELLS = 256
MAX_TERMS = 8192


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def keys(d, expected, label):
    require(type(d) is dict and set(d) == set(expected.split()),
            f"{label}: unexpected or missing fields")


def rational(s):
    require(type(s) is str and 0 < len(s) <= 96, "invalid rational string")
    v = F(s)
    require(str(v) == s, "noncanonical rational")
    return v


def mesh(raw):
    require(type(raw) is list and 2 <= len(raw) <= MAX_CELLS + 1,
            "invalid break count")
    m = [rational(s) for s in raw]
    require(m[0] == 0 and m[-1] == 1
            and all(a < b for a, b in zip(m, m[1:])),
            "mesh must be strictly increasing from 0 to 1")
    return m


def polynomial(raw):
    require(type(raw) is list and len(raw) <= (MAX_DEGREE + 1)**2,
            "invalid polynomial")
    out = {}
    for term in raw:
        require(type(term) is list and len(term) == 3, "invalid monomial")
        i, j, c = term
        require(type(i) is int and type(j) is int
                and 0 <= i <= MAX_DEGREE and 0 <= j <= MAX_DEGREE,
                "invalid monomial exponent")
        require((i, j) not in out, "duplicate monomial")
        out[i, j] = rational(c)
    return out


def half(raw):
    keys(raw, "t_breaks x_breaks pieces", "half")
    t, x = mesh(raw["t_breaks"]), mesh(raw["x_breaks"])
    nt, nx = len(t)-1, len(x)-1
    require(nt*nx <= MAX_CELLS, "cell budget exceeded")
    rows = raw["pieces"]
    require(type(rows) is list and len(rows) == nt, "incomplete t cells")
    result = []
    nterms = 0
    for row in rows:
        require(type(row) is list and len(row) == nx, "incomplete x cells")
        polys = [polynomial(p) for p in row]
        nterms += sum(map(len, polys))
        require(nterms <= MAX_TERMS, "term budget exceeded")
        result.append(polys)
    return t, x, result


def trace(poly, axis, point, order):
    """Return sparse exact polynomial in the *other* coordinate."""
    out = {}
    for ij, c in poly.items():
        n, k = ij[axis], ij[1-axis]
        if n >= order:
            factor = math.prod(range(n-order+1, n+1))
            out[k] = out.get(k, F(0)) + c*factor*point**(n-order)
    return {k: c for k, c in out.items() if c}


def verify(data):
    keys(data, "schema join_order upper lower", "certificate")
    require(data["schema"] == SCHEMA, "unsupported schema")
    a = data["join_order"]
    require(type(a) is int and a in (0, 1, 2), "unsupported join order")
    u, l = half(data["upper"]), half(data["lower"])
    require(u[0] == l[0], "upper/lower t meshes differ")
    counts = {"time": 0, "height": 0, "plane": 0}

    def check(p, q, axis, point, sign, label, category):
        for o in range(a+1):
            lhs = trace(p, axis, point, o)
            rhs = {k: sign**o*v for k, v in trace(q, axis, point, o).items()}
            require(lhs == rhs, f"{label}: polynomial trace mismatch at order {o}")
            counts[category] += 1

    for name, (t, x, p) in (("upper", u), ("lower", l)):
        for i in range(1, len(t)-1):
            for j in range(len(x)-1):
                check(p[i-1][j], p[i][j], 0, t[i], 1,
                      f"{name} t interface ({i},{j})", "time")
        for i in range(len(t)-1):
            for j in range(1, len(x)-1):
                check(p[i][j-1], p[i][j], 1, x[j], 1,
                      f"{name} x interface ({i},{j})", "height")
    for i in range(len(u[0])-1):
        check(u[2][i][0], l[2][i][0], 1, F(0), -1,
              f"reflected plane t cell {i}", "plane")
    return {"status": "reference-only-verified", "join_order": a,
            "trace_equalities": counts, "upstream_mapping_verified": False,
            "full_certificate_verified": False}


def unique(pairs):
    d = {}
    for k, v in pairs:
        require(k not in d, f"duplicate JSON key: {k}")
        d[k] = v
    return d


def main(argv):
    try:
        require(len(argv) == 1, "provide exactly one normalized JSON file")
        with Path(argv[0]).open("rb") as f:
            raw = f.read(MAX_BYTES+1)
        require(len(raw) <= MAX_BYTES, "input byte budget exceeded")
        report = verify(json.loads(raw, object_pairs_hook=unique))
    except (ValueError, ZeroDivisionError, OSError, RecursionError) as e:
        print(json.dumps({"status": "rejected", "error": str(e)}))
        return 2
    print(json.dumps(report, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

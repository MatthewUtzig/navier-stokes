#!/usr/bin/env python3
"""Exact reference checks of selected IsWeightValues scalar predicates."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import sys
from spline_polynomial_join_audit import (
    MAX_BYTES, half, keys, rational, require, trace, unique, verify,
)

SCHEMA = "navier_stokes.spline_weight_predicates.v1"
POLICY = {
    "strain": (2, 0, "core", True),
    "vorticity": (2, 0, "core", False),
    "eps": (0, 1, "flat", True),
    "mu": (0, 2, "flat", True),
}
MAX_BERNSTEIN_DEGREE = 8
MAX_BOXES = 2048
MAX_DEPTH = 4


def transform(n, a, b):
    """Row k, column i: Bernstein coefficient k of (a+(b-a)s)^i."""
    return [[sum((F(comb(i,r)*comb(k,r), comb(n,r))
                  * a**(i-r)*(b-a)**r for r in range(min(i,k)+1)), F(0))
             for i in range(n+1)] for k in range(n+1)]


def bernstein(poly, box):
    """Exact tensor Bernstein coefficients on the closed rational box."""
    t0, t1, x0, x1 = box
    require(t0 < t1 and x0 < x1, "invalid Bernstein box")
    nonzero = {ij:c for ij,c in poly.items() if c}
    n = max((ij[0] for ij in nonzero), default=0)
    m = max((ij[1] for ij in nonzero), default=0)
    require(max(n,m) <= MAX_BERNSTEIN_DEGREE, "Bernstein degree budget exceeded")
    T, X = transform(n,t0,t1), transform(m,x0,x1)
    tmp = [[sum((T[k][i]*nonzero.get((i,j),F(0)) for i in range(n+1)), F(0))
            for j in range(m+1)] for k in range(n+1)]
    return [[sum((tmp[k][j]*X[l][j] for j in range(m+1)), F(0))
             for l in range(m+1)] for k in range(n+1)]


def positivity(poly, box, remaining, counter, level=0):
    """Return a proven rational lower bound, or fail closed."""
    counter[0] += 1
    require(counter[0] <= MAX_BOXES, "Bernstein box budget exceeded")
    B = bernstein(poly, box)
    lower = min(map(min, B))
    if lower >= 0:
        return lower
    corners = [B[0][0], B[0][-1], B[-1][0], B[-1][-1]]
    require(min(corners) >= 0, "negative value at a box corner")
    require(remaining > 0, "nonnegativity unresolved at subdivision budget")
    t0,t1,x0,x1 = box
    if level % 2 == 0:
        mid = (t0+t1)/2
        boxes = [(t0,mid,x0,x1),(mid,t1,x0,x1)]
    else:
        mid = (x0+x1)/2
        boxes = [(t0,t1,x0,mid),(t0,t1,mid,x1)]
    return min(positivity(poly, b, remaining-1, counter, level+1)
               for b in boxes)


def constant(p):
    require(all(not c or ij == (0,0) for ij,c in p.items()),
            "core polynomial is not constant")
    return p.get((0,0), F(0))


def verify_weight(data, *, _prove_cell=positivity):
    """Verify field predicates; optional cell prover is trusted internal code."""
    keys(data, "schema kind decay central_radius max_subdivision_depth chart", "weight")
    require(data["schema"] == SCHEMA, "unsupported weight schema")
    kind = data["kind"]
    require(type(kind) is str and kind in POLICY, "unknown weight kind")
    order, decay, shape, need_nonneg = POLICY[kind]
    require(type(data["decay"]) is int and data["decay"] == decay,
            "incorrect decay exponent")
    depth = data["max_subdivision_depth"]
    require(type(depth) is int and 0 <= depth <= MAX_DEPTH,
            "invalid subdivision depth")
    chart = data["chart"]
    report = verify(chart)
    require(report["join_order"] == order, "incorrect required join order")
    halves = [half(chart["upper"]), half(chart["lower"])]
    values = []
    if shape == "core":
        r = rational(data["central_radius"])
        require(r > 0 and r in halves[0][0], "central radius not a positive t break")
        for t, x, p in halves:
            for i in range(len(t)-1):
                if t[i+1] <= r:
                    values.extend(constant(q) for q in p[i])
    else:
        require(data["central_radius"] is None, "flat fields do not use central radius")
        for _, _, p in halves:
            for q in p[0]:
                tr = trace(q, 0, F(0), 0)
                require(set(tr) <= {0}, "origin trace is not constant")
                values.append(tr.get(0, F(0)))
    require(bool(values) and all(v == values[0] for v in values),
            "no common constant across required cells")
    boxes = [0]
    lower = None
    if need_nonneg:
        bounds = []
        for t,x,p in halves:
            for i in range(len(t)-1):
                for j in range(len(x)-1):
                    bounds.append(_prove_cell(p[i][j], (t[i],t[i+1],x[j],x[j+1]),
                                             depth, boxes))
        lower = str(min(bounds))
    return {"status":"reference-only-verified", "kind":kind, "join_order":order,
            "decay":decay, "shape":shape, "common_constant":str(values[0]),
            "nonnegativity":"certified" if need_nonneg else "not-required",
            "certified_lower_bound":lower, "bernstein_boxes_checked":boxes[0],
            "upstream_mapping_verified":False, "full_certificate_verified":False}


def main(argv):
    try:
        require(len(argv)==1, "provide exactly one normalized weight JSON file")
        with Path(argv[0]).open("rb") as f:
            raw=f.read(MAX_BYTES+1)
        require(len(raw)<=MAX_BYTES, "input byte budget exceeded")
        report=verify_weight(json.loads(raw, object_pairs_hook=unique))
    except (ValueError, ZeroDivisionError, OSError, RecursionError) as exc:
        print(json.dumps({"status":"rejected-or-unresolved","error":str(exc)}))
        return 2
    print(json.dumps(report, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Exact rational sufficient matrix-polynomial coercivity certificate."""
from fractions import Fraction as F
import json
import sys
from bernstein_cell_bound import (
    require, rat, power_to_bernstein, split_x, split_y, evaluate, load
)

SCHEMA = "navier_stokes.bernstein_matrix_bound.v1"


def negative_witness(a):
    """For a rational symmetric matrix, return v with v^T A v<0, or None iff PSD."""
    n = len(a)
    if n == 0:
        return None
    p, b = a[0][0], a[0][1:]
    c = tuple(row[1:] for row in a[1:])
    if p < 0:
        return (F(1),) + (F(0),)*(n-1)
    if p == 0:
        for j, bj in enumerate(b):
            if bj:
                w = [F(0)]*n
                w[0] = -(abs(c[j][j])+1)/(2*bj)
                w[j+1] = F(1)
                return tuple(w)
        w = negative_witness(c)
        return None if w is None else (F(0),)+w
    s = tuple(tuple(c[i][j]-b[i]*b[j]/p for j in range(n-1))
              for i in range(n-1))
    w = negative_witness(s)
    if w is None:
        return None
    return (-sum((v*z for v,z in zip(b,w)), F(0))/p,) + w


def quadratic(a, v):
    return sum((v[i]*a[i][j]*v[j] for i in range(len(v))
                for j in range(len(v))), F(0))


def parse(data):
    require(type(data) is dict and set(data) == {
        "schema","dimension","terms","threshold","max_depth","max_cells"},
        "unexpected or missing fields")
    require(data["schema"] == SCHEMA, "unknown schema")
    n, depth, cells = data["dimension"], data["max_depth"], data["max_cells"]
    require(type(n) is int and 1 <= n <= 4, "invalid dimension")
    require(type(depth) is int and 0 <= depth <= 6, "invalid depth")
    require(type(cells) is int and 1 <= cells <= 256, "invalid cell cap")
    threshold = rat(data["threshold"])
    pairs = [(i,j) for i in range(n) for j in range(i,n)]
    polys = {pair:{} for pair in pairs}
    terms = data["terms"]
    require(type(terms) is list and len(terms) <= 490, "invalid term count")
    for t in terms:
        require(type(t) is list and len(t) == 5, "invalid matrix term")
        i,j,p,q,c = t
        require(all(type(k) is int for k in (i,j,p,q)) and
                0 <= i <= j < n and 0 <= p <= 6 and 0 <= q <= 6,
                "invalid upper-triangle index or exponent")
        require((p,q) not in polys[i,j], "duplicate matrix monomial")
        polys[i,j][p,q] = rat(c)
    # All entries use the same tensor bidegree, including constant zero entries.
    m = max((p for a in polys.values() for p,q in a), default=0)
    k = max((q for a in polys.values() for p,q in a), default=0)
    for i,j in pairs:
        a = polys[i,j]
        a.setdefault((m,k), F(0))
        if i == j:
            a[0,0] = a.get((0,0), F(0))-threshold
    return n, pairs, polys, depth, cells


def matrix_from_entries(n, pairs, values):
    a = [[F(0)]*n for _ in range(n)]
    for (i,j), v in zip(pairs, values):
        a[i][j] = a[j][i] = v
    return tuple(tuple(row) for row in a)


def split_all(grids):
    """Same four dyadic restrictions applied entrywise."""
    children = [[],[],[],[]]
    for g in grids:
        left,right = split_x(g)
        ll,lu = split_y(left)
        rl,ru = split_y(right)
        for dst,src in zip(children,(ll,lu,rl,ru)):
            dst.append(src)
    return tuple(tuple(c) for c in children)


def verify(data):
    n,pairs,polys,depth_cap,cell_cap = parse(data)
    root = tuple(power_to_bernstein(polys[pair]) for pair in pairs)
    todo = [(root,0,F(0),F(0),F(1))]
    visited,leaves,unknown = 0,0,0
    base = {"full_certificate_verified": False,
            "upstream_mapping_verified": False}
    while todo and visited < cell_cap:
        grids,d,x,y,h = todo.pop()
        visited += 1
        m,k = len(grids[0]),len(grids[0][0])
        def at(i,j):
            return matrix_from_entries(n,pairs,(g[i][j] for g in grids))
        if all(negative_witness(at(i,j)) is None
               for i in range(m) for j in range(k)):
            leaves += 1
            continue
        for i,xx in ((0,x),(-1,x+h)):
            for j,yy in ((0,y),(-1,y+h)):
                a = at(i,j)
                v = negative_witness(a)
                if v is not None:
                    direct = matrix_from_entries(n,pairs,
                        (evaluate(polys[pair],xx,yy) for pair in pairs))
                    require(direct == a, "corner invariant failed")
                    value = quadratic(direct,v)
                    require(value < 0, "negative-witness invariant failed")
                    return dict(base,status="COUNTEREXAMPLE",visited=visited,
                                point=[str(xx),str(yy)],vector=list(map(str,v)),
                                shifted_quadratic=str(value))
        if d == depth_cap:
            unknown += 1
            continue
        ll,lu,rl,ru = split_all(grids)
        h /= 2
        todo.extend([(ru,d+1,x+h,y+h,h),(rl,d+1,x+h,y,h),
                     (lu,d+1,x,y+h,h),(ll,d+1,x,y,h)])
    if todo or unknown:
        return dict(base,status="INCONCLUSIVE",visited=visited,
                    certified_leaves=leaves,unresolved_cells=unknown+len(todo))
    return dict(base,status="CERTIFIED",visited=visited,
                certified_leaves=leaves,lower_bound=data["threshold"])


def main():
    try:
        require(len(sys.argv)==2,"usage: checker input.json")
        result = verify(load(sys.argv[1]))
        print(json.dumps(result,sort_keys=True))
        return 0 if result["status"] == "CERTIFIED" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError) as e:
        print(json.dumps({"status":"REJECTED","reason":str(e),
                          "full_certificate_verified":False}))
        return 2


if __name__ == "__main__":
    sys.exit(main())

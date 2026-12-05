#!/usr/bin/env python3
"""Exact principal-minor Bernstein PSD certificate on a unit square.

Same input as bernstein_matrix_bound, with tighter dimension/degree caps.
A certificate is local polynomial evidence, not an Appendix B mapping.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
import json
import sys

from bernstein_cell_bound import evaluate, load, power_to_bernstein, require
from bernstein_matrix_bound import (
    matrix_from_entries, negative_witness, parse, quadratic, split_all
)


def multiply(a, b):
    out = {}
    for (i, j), c in a.items():
        if c:
            for (k, l), d in b.items():
                if d:
                    key = (i+k, j+l)
                    out[key] = out.get(key, F(0)) + c*d
    return {key: value for key, value in out.items() if value}


def principal_minor(polys, indices):
    """Leibniz determinant over Q[x,y], including exact cancellation."""
    n = len(indices)
    out = {}
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i+1,n))
        term = {(0,0): F(-1 if inversions % 2 else 1)}
        for i, j in enumerate(p):
            a, b = sorted((indices[i], indices[j]))
            term = multiply(term, polys[a,b])
        for key, val in term.items():
            out[key] = out.get(key, F(0)) + val
    return {key: value for key, value in out.items() if value}


def verify(data):
    n, pairs, polys, depth_cap, cell_cap = parse(data)
    require(n <= 3, "principal-minor dimension cap")
    require(all(i <= 4 and j <= 4 for p in polys.values() for i,j in p),
            "principal-minor entry-degree cap")
    minors = [principal_minor(polys, indices)
              for k in range(1,n+1) for indices in combinations(range(n),k)]
    root = tuple(power_to_bernstein(p) for p in minors)
    todo = [(root,0,F(0),F(0),F(1))]
    visited = leaves = unknown = 0
    base = {"upstream_mapping_verified": False,
            "full_certificate_verified": False,
            "principal_minors": len(minors)}
    while todo and visited < cell_cap:
        grids,d,x,y,h = todo.pop()
        visited += 1
        if all(v >= 0 for g in grids for row in g for v in row):
            leaves += 1
            continue
        for i, xx in ((0,x),(-1,x+h)):
            for j, yy in ((0,y),(-1,y+h)):
                for g,p in zip(grids,minors):
                    if g[i][j] < 0:
                        require(evaluate(p,xx,yy) == g[i][j],
                                "minor corner invariant failed")
                        a = matrix_from_entries(n,pairs,
                            (evaluate(polys[pair],xx,yy) for pair in pairs))
                        v = negative_witness(a)
                        require(v is not None, "negative minor without witness")
                        value = quadratic(a,v)
                        require(value < 0, "invalid negative witness")
                        return dict(base,status="COUNTEREXAMPLE",visited=visited,
                                    point=list(map(str,(xx,yy))),
                                    vector=list(map(str,v)),
                                    shifted_quadratic=str(value))
        if d == depth_cap:
            unknown += 1
            continue
        ll,lu,rl,ru = split_all(grids)
        k = h/2
        todo.extend([(ru,d+1,x+k,y+k,k),(rl,d+1,x+k,y,k),
                     (lu,d+1,x,y+k,k),(ll,d+1,x,y,k)])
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
    except (ValueError, ZeroDivisionError, OSError, RecursionError) as e:
        print(json.dumps({"status":"REJECTED","reason":str(e),
                          "full_certificate_verified":False}))
        return 2


if __name__ == "__main__":
    sys.exit(main())

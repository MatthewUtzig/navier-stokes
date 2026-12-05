#!/usr/bin/env python3
"""Exact one-sided curvature certificate for symmetric rational cell matrices."""
from fractions import Fraction as F
from itertools import combinations
import json
import sys

SCHEMA = "navier_stokes.cell_matrix_curvature.v1"

def require(ok, message):
    if not ok:
        raise ValueError(message)

def rat(s):
    require(type(s) is str and 0 < len(s) <= 96, "invalid rational")
    v = F(s)
    require(str(v) == s, "noncanonical rational")
    return v

def pairs(items):
    result = {}
    for k, v in items:
        require(k not in result, "duplicate JSON key")
        result[k] = v
    return result

def parse(data):
    require(type(data) is dict and set(data) ==
            {"schema", "dimension", "terms", "threshold", "max_depth", "max_cells"},
            "invalid fields")
    require(data["schema"] == SCHEMA, "invalid schema")
    d, depth, cap = data["dimension"], data["max_depth"], data["max_cells"]
    require(type(d) is int and 1 <= d <= 4, "invalid dimension")
    require(type(depth) is int and 0 <= depth <= 6, "invalid depth")
    require(type(cap) is int and 1 <= cap <= 256, "invalid cell cap")
    terms = data["terms"]
    require(type(terms) is list and len(terms) <= 490, "invalid terms")
    p, seen = {}, set()
    for term in terms:
        require(type(term) is list and len(term) == 5, "invalid term")
        r, s, i, j, c = term
        require(all(type(k) is int for k in (r, s, i, j)) and
                0 <= r <= s < d and 0 <= i <= 6 and 0 <= j <= 6,
                "invalid indices")
        require((r, s, i, j) not in seen, "duplicate term")
        seen.add((r, s, i, j))
        m = p.setdefault((i,j), [[F(0) for _ in range(d)] for _ in range(d)])
        m[r][s] = m[s][r] = rat(c)
    return d, p, rat(data["threshold"]), depth, cap

def det(a):
    a = [list(row) for row in a]
    n, value = len(a), F(1)
    for k in range(n):
        r = next((r for r in range(k,n) if a[r][k]), None)
        if r is None:
            return F(0)
        if r != k:
            a[k], a[r] = a[r], a[k]
            value = -value
        pivot = a[k][k]
        value *= pivot
        for r in range(k+1,n):
            q = a[r][k]/pivot
            for s in range(k+1,n):
                a[r][s] -= q*a[k][s]
            a[r][k] = F(0)
    return value

def negative_minor(a, shift):
    d = len(a)
    for k in range(1,d+1):
        for ids in combinations(range(d),k):
            m = [[a[r][s]-(shift if r == s else 0) for s in ids] for r in ids]
            v = det(m)
            if v < 0:
                return ids, v
    return None

def evaluate(p, d, x, y):
    a = [[F(0) for _ in range(d)] for _ in range(d)]
    for (i,j), m in p.items():
        factor = x**i*y**j
        for r in range(d):
            for s in range(d):
                a[r][s] += factor*m[r][s]
    return a

def upper_eigenvalue(m):
    return max(m[r][r]+sum(abs(c) for s,c in enumerate(m[r]) if s != r)
               for r in range(len(m)))

def curvature(p, box, axis):
    a,b,c,d = box
    lo, hi = (a,c), (b,d)
    total = F(0)
    for (i,j), m in p.items():
        powers = [i,j]
        k = powers[axis]
        if k < 2:
            continue
        powers[axis] -= 2
        g = upper_eigenvalue(m)
        point = hi if g >= 0 else lo
        total += k*(k-1)*g*point[0]**powers[0]*point[1]**powers[1]
    return max(F(0), total)

def verify(data):
    d,p,threshold,depth_cap,cap = parse(data)
    todo = [((F(0),F(1),F(0),F(1)),0)]
    visited, leaves, unknown = 0,0,0
    result = {"upstream_mapping_verified": False, "full_certificate_verified": False}
    while todo and visited < cap:
        box, depth = todo.pop()
        visited += 1
        a,b,c,e = box
        penalty = ((b-a)**2*curvature(p,box,0)+(e-c)**2*curvature(p,box,1))/8
        good = True
        for x,y in ((a,c),(a,e),(b,c),(b,e)):
            m = evaluate(p,d,x,y)
            bad = negative_minor(m,threshold)
            if bad:
                ids, val = bad
                return dict(result,status="COUNTEREXAMPLE",visited=visited,
                            point=[str(x),str(y)],minor=list(ids),determinant=str(val))
            if negative_minor(m,threshold+penalty):
                good = False
        if good:
            leaves += 1
        elif depth == depth_cap:
            unknown += 1
        else:
            midx,midy = (a+b)/2,(c+e)/2
            todo.extend((child,depth+1) for child in (
                (a,midx,c,midy),(a,midx,midy,e),(midx,b,c,midy),(midx,b,midy,e)))
    return dict(result,status="INCONCLUSIVE" if todo or unknown else "CERTIFIED",
                visited=visited,certified_leaves=leaves,unresolved=unknown+len(todo))

def main():
    try:
        require(len(sys.argv)==2, "expected one JSON path")
        with open(sys.argv[1],"rb") as f:
            raw = f.read(65537)
        require(len(raw)<=65536,"input too large")
        report = verify(json.loads(raw,object_pairs_hook=pairs))
        print(json.dumps(report,sort_keys=True))
        return 0 if report["status"]=="CERTIFIED" else 1
    except (ValueError,TypeError,ZeroDivisionError,OverflowError,OSError,RecursionError) as e:
        print(json.dumps({"status":"INVALID","error":str(e)}))
        return 2

if __name__ == "__main__":
    sys.exit(main())

"""Exact bounded rational-matrix index cover with denominator sign proof."""
from fractions import Fraction as F
import json
import sys

from bernstein_cell_bound import load, power_to_bernstein, rat, require
from bernstein_matrix_bound import SCHEMA as MATRIX_SCHEMA, parse, split_all
from bernstein_characteristic_bound import characteristic_coefficients
from b41_descartes_index import upper_nonnegative_roots
from b41_bernstein_positive_index import sign_intervals

SCHEMA = "navier_stokes.rational_bernstein_positive_index.v1"


def prepare(data):
    require(type(data) is dict and data.get("schema") == SCHEMA
            and "denominator_terms" in data and "max_nonpositive" in data
            and "threshold" in data, "invalid rational index schema")
    raw_q = data["denominator_terms"]
    require(type(raw_q) is list and len(raw_q) <= 49,
            "invalid denominator term count")
    q = {}
    for term in raw_q:
        require(type(term) is list and len(term)==3, "invalid denominator term")
        i,j,c = term
        require(type(i) is int and type(j) is int and 0 <= i <= 6
                and 0 <= j <= 6 and (i,j) not in q,
                "invalid or duplicate denominator exponent")
        q[i,j] = rat(c)
    threshold = rat(data["threshold"])
    b = data["max_nonpositive"]
    matrix = {k:v for k,v in data.items()
              if k not in ("denominator_terms","max_nonpositive")}
    matrix["schema"] = MATRIX_SCHEMA
    matrix["threshold"] = "0"
    n,pairs,polys,depth_cap,cell_cap = parse(matrix)
    require(type(b) is int and 0 <= b < n, "invalid nonpositive budget")
    require(all(n*i<=12 and n*j<=12
                for p in [*polys.values(),q] for i,j in p),
            "characteristic polynomial degree cap")
    for i in range(n):
        p=polys[i,i]
        for ij,c in q.items():
            p[ij]=p.get(ij,F(0))-threshold*c
    a=[[polys[tuple(sorted((i,j)))] for j in range(n)] for i in range(n)]
    coeffs=characteristic_coefficients(a)
    grids=(power_to_bernstein(q),*(power_to_bernstein(c) for c in coeffs))
    return n,b,depth_cap,cell_cap,grids


def leaf_bound(grids):
    """None if the denominator may be zero; otherwise a safe index bound."""
    values=[c for row in grids[0] for c in row]
    if min(values)>0:
        sign=1
    elif max(values)<0:
        sign=-1
    else:
        return None
    intervals=sign_intervals(grids[1:])
    if sign==-1:
        intervals=[(-hi,-lo) if k%2 else (lo,hi)
                   for k,(lo,hi) in enumerate(intervals)]
    return upper_nonnegative_roots(intervals)


def verify(data):
    n,b,depth_cap,cell_cap,root=prepare(data)
    todo=[(root,0)]
    visited=certified=unknown=den_unknown=worst=0
    while todo and visited<cell_cap:
        grids,depth=todo.pop()
        visited+=1
        upper=leaf_bound(grids)
        if upper is not None and upper<=b:
            certified+=1
            worst=max(worst,upper)
        elif depth==depth_cap:
            unknown+=1
            den_unknown+=int(upper is None)
        else:
            todo.extend((child,depth+1) for child in split_all(grids))
    complete=not todo and not unknown
    return dict(status="CERTIFIED" if complete else "INCONCLUSIVE",
                visited=visited, certified_leaves=certified,
                unresolved_cells=unknown+len(todo),
                unresolved_denominator_leaves=den_unknown,
                denominator_nonzero_verified=complete,
                max_nonpositive=worst if complete else None,
                positive_index_lower_bound=n-worst if complete else None,
                upstream_mapping_verified=False, full_certificate_verified=False)


if __name__=="__main__":
    if len(sys.argv)!=2:
        raise SystemExit("usage: b41_rational_bernstein_index.py INPUT.json")
    print(json.dumps(verify(load(sys.argv[1])),sort_keys=True))

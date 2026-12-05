"""Bounded exact cell-local polynomial frames over a complete dyadic cover."""
from fractions import Fraction as F
from math import comb
import json
import sys
from bernstein_cell_bound import load, rat, require
from bernstein_characteristic_bound import add_scaled
from b41_bernstein_index_replay import validate_paths
from b41_polynomial_state_maps import keys, parse_map, terms
from b41_polynomial_block_index import SCHEMA as BLOCK, DEBT_SCHEMA, verify as block_verify

SCHEMA = "navier_stokes.local_frame_cover.v1"


def restrict(p, path):
    ix = iy = 0
    for c in path:
        ix = 2*ix+int(c)//2
        iy = 2*iy+int(c)%2
    h = F(1, 2**len(path))
    x, y = ix*h, iy*h
    out = {}
    for (a,b),v in p.items():
        for i in range(a+1):
            for j in range(b+1):
                z = v*comb(a,i)*comb(b,j)*x**(a-i)*y**(b-j)*h**(i+j)
                add_scaled(out, {(i,j):z})
    return out


def verify(data):
    keys(data, "schema dimension form_terms threshold min_positive max_depth max_cells leaves")
    require(data["schema"] == SCHEMA, "invalid local frame schema")
    n,r,depth,cells = (data[x] for x in ("dimension","min_positive","max_depth","max_cells"))
    require(type(n) is int and 1 <= n <= 16 and type(r) is int and 1 <= r <= n,
            "invalid dimensions or index")
    require(type(depth) is int and 0 <= depth <= 6 and type(cells) is int and 1 <= cells <= 256,
            "invalid budget")
    M = parse_map(n,n,data["form_terms"])
    require(all(t[0] <= t[1] for t in data["form_terms"]), "not upper triangle")
    rat(data["threshold"])
    leaves = data["leaves"]
    require(type(leaves) is list and 1 <= len(leaves) <= cells, "invalid leaves")
    for leaf in leaves:
        keys(leaf,"path frame_dimension frame_terms blocks weights")
    validate_paths([leaf["path"] for leaf in leaves],depth,cells)
    visited = (4*len(leaves)-1)//3
    receipts = []
    lower = n
    def report(status, reason):
        return dict(status=status, reason=reason, visited_cells=visited,
                    positive_index_lower_bound=lower if status=="CERTIFIED" else None,
                    leaf_receipts=receipts, upstream_mapping_verified=False,
                    full_certificate_verified=False,dispatch_authorized=False)
    for leaf in sorted(leaves,key=lambda d:d["path"]):
        if visited >= cells:
            return report("INCONCLUSIVE","CELL_CAP")
        local = terms([[restrict(p,leaf["path"]) for p in row] for row in M])
        if any(len(t[-1])>96 for t in local):
            return report("INCONCLUSIVE","RESTRICTION_ARITHMETIC_CAP")
        weight = leaf["weights"]
        sub = dict(schema=BLOCK if weight is None else DEBT_SCHEMA,
                   dimension=n,frame_dimension=leaf["frame_dimension"],
                   form_terms=local,frame_terms=leaf["frame_terms"],threshold=data["threshold"],
                   blocks=leaf["blocks"],max_depth=depth,max_cells=cells-visited)
        if weight is not None:
            sub["weights"]=weight
        checked=block_verify(sub)
        visited+=checked["visited_cells"]
        if checked["status"]!="CERTIFIED" or checked["positive_index_lower_bound"]<r:
            return report("INCONCLUSIVE","LEAF_INDEX_NOT_CERTIFIED")
        lower=min(lower,checked["positive_index_lower_bound"])
        receipts.append(dict(path=leaf["path"],certificate=checked))
    return report("CERTIFIED","COMPLETE_LOCAL_FRAME_COVER")


if __name__=="__main__":
    if len(sys.argv)!=2:
        raise SystemExit("usage: b41_local_frame_cover.py INPUT.json")
    print(json.dumps(verify(load(sys.argv[1])),sort_keys=True))

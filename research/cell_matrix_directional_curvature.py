#!/usr/bin/env python3
"""Matrix-directional refinement of the exact whole-cell curvature check."""
from fractions import Fraction as F
from itertools import product
import json
import sys
from cell_matrix_curvature import (
    SCHEMA as BASE, parse, require, pairs, negative_minor, evaluate,
)

SCHEMA = "navier_stokes.cell_matrix_directional_curvature.v1"

def upper_curvature(p, dimension, box, axis):
    a,b,c,d = box
    H = [[F(0) for _ in range(dimension)] for _ in range(dimension)]
    for (i,j), M in p.items():
        powers = [i,j]
        k = powers[axis]
        if k < 2:
            continue
        powers[axis] -= 2
        lo = a**powers[0]*c**powers[1]
        hi = b**powers[0]*d**powers[1]
        # M = Mplus - Mminus, both PSD by diagonal dominance.
        # hi*Mplus - lo*Mminus = ((hi+lo)M+(hi-lo)D)/2.
        for r in range(dimension):
            D = sum(abs(x) for x in M[r])
            for s in range(dimension):
                H[r][s] += F(k*(k-1),2)*(
                    (hi+lo)*M[r][s]+((hi-lo)*D if r==s else 0))
    return H

def verify(data):
    require(type(data) is dict and data.get("schema")==SCHEMA,"invalid schema")
    return verify_parsed(*parse(dict(data,schema=BASE)))

def verify_parsed(d,p,threshold,depth_cap,cap):
    """Internal exact arithmetic routine; public JSON validation stays in verify."""
    todo = [((F(0),F(1),F(0),F(1)),0)]
    visited,leaves,unknown = 0,0,0
    result = {"upstream_mapping_verified":False,"full_certificate_verified":False}
    while todo and visited < cap:
        box,depth = todo.pop()
        visited += 1
        a,b,c,e = box
        Hx,Hy = upper_curvature(p,d,box,0),upper_curvature(p,d,box,1)
        dx,dy = (b-a)**2/8,(e-c)**2/8
        good = True
        for x,y in product((a,b),(c,e)):
            M = evaluate(p,d,x,y)
            bad = negative_minor(M,threshold)
            if bad:
                ids,v = bad
                return dict(result,status="COUNTEREXAMPLE",visited=visited,
                            point=[str(x),str(y)],minor=list(ids),determinant=str(v))
            for u,v in ((dx,F(0)),(F(0),dy),(dx,dy)):
                shifted = [[M[r][s]-u*Hx[r][s]-v*Hy[r][s]
                            for s in range(d)] for r in range(d)]
                if negative_minor(shifted,threshold):
                    good = False
        if good:
            leaves += 1
        elif depth == depth_cap:
            unknown += 1
        else:
            mx,my=(a+b)/2,(c+e)/2
            todo.extend((q,depth+1) for q in
                        ((a,mx,c,my),(a,mx,my,e),(mx,b,c,my),(mx,b,my,e)))
    return dict(result,status="INCONCLUSIVE" if todo or unknown else "CERTIFIED",
                visited=visited,certified_leaves=leaves,unresolved=unknown+len(todo))

def main():
    try:
        require(len(sys.argv)==2,"expected one JSON path")
        with open(sys.argv[1],"rb") as f:
            raw=f.read(65537)
        require(len(raw)<=65536,"input too large")
        report=verify(json.loads(raw,object_pairs_hook=pairs))
        print(json.dumps(report,sort_keys=True))
        return 0 if report["status"]=="CERTIFIED" else 1
    except (ValueError,TypeError,ZeroDivisionError,OverflowError,OSError,RecursionError) as e:
        print(json.dumps({"status":"INVALID","error":str(e)}))
        return 2

if __name__=="__main__":
    sys.exit(main())

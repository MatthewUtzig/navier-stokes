#!/usr/bin/env python3
"""Exact common-kernel reduction before directional cell curvature."""
from fractions import Fraction as F
import json
import sys
from cell_matrix_curvature import SCHEMA as BASE, parse, require, pairs
from cell_matrix_directional_curvature import verify_parsed

SCHEMA = "navier_stokes.cell_matrix_common_kernel.v1"

def shifted(p,d,threshold):
    B={k:[row[:] for row in M] for k,M in p.items()}
    C=B.setdefault((0,0),[[F(0) for _ in range(d)] for _ in range(d)])
    for i in range(d):
        C[i][i]-=threshold
    return B

def row_basis(B,d):
    """Return independent original rows spanning all coefficient row spaces."""
    basis,echelon=[],[]
    for M in B.values():
        for original in M:
            r=list(original)
            for pivot,e in echelon:
                c=r[pivot]
                r=[a-c*b for a,b in zip(r,e)]
            pivot=next((i for i,x in enumerate(r) if x),None)
            if pivot is not None:
                basis.append(original[:])
                echelon.append((pivot,[x/r[pivot] for x in r]))
                if len(basis)==d:
                    return basis
    return basis

def compress(B,basis):
    """Columns of K are the transposed basis rows; return K^T B K."""
    return {k:[[sum(v[r]*M[r][s]*w[s] for r in range(len(v))
                    for s in range(len(w))) for w in basis] for v in basis]
            for k,M in B.items()}

def verify(data):
    require(type(data) is dict and data.get("schema")==SCHEMA,"invalid schema")
    d,p,threshold,depth,cap=parse(dict(data,schema=BASE))
    B=shifted(p,d,threshold)
    basis=row_basis(B,d)
    rank=len(basis)
    if rank==0:
        return {"status":"CERTIFIED","dimension":d,"compressed_dimension":0,
                "basis_rows":[],"visited":0,"certified_leaves":1,"unresolved":0,
                "reason":"shifted polynomial identically zero",
                "upstream_mapping_verified":False,"full_certificate_verified":False}
    if rank==d:
        report=verify_parsed(d,p,threshold,depth,cap)
        basis=[[F(i==j) for j in range(d)] for i in range(d)]
    else:
        report=verify_parsed(rank,compress(B,basis),F(0),depth,cap)
    return dict(report,dimension=d,compressed_dimension=rank,
                basis_rows=[[str(x) for x in v] for v in basis],
                minor_space="original" if rank==d else "compressed_congruence")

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

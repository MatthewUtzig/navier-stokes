#!/usr/bin/env python3
"""Rational physical derivative bounds for normalized Appendix B weights."""
from fractions import Fraction as F
from math import prod
from pathlib import Path
import json
import sys
from spline_polynomial_join_audit import (
    MAX_BYTES, half, keys, rational, require, unique,
)
from spline_weight_predicates_audit import (
    MAX_BERNSTEIN_DEGREE, bernstein, verify_weight,
)

from spline_box_sos_audit import SCHEMA as SOS_SCHEMA, verify_sos_weight

SCHEMA = "navier_stokes.chart_physical_regularity.v1"
ORDERS = {(0,0):"P",(1,0):"Pt",(0,1):"Px",
          (2,0):"Ptt",(1,1):"Ptx",(0,2):"Pxx"}


def derivative(p,a,b):
    return {(i-a,j-b):c*prod(range(i-a+1,i+1))*prod(range(j-b+1,j+1))
            for (i,j),c in p.items() if i>=a and j>=b and c}


def abs_bound(p,box):
    """Exact coefficient enclosure, tightened by Bernstein when affordable."""
    _,t1,_,x1=box
    cap=sum((abs(c)*t1**i*x1**j for (i,j),c in p.items()), F(0))
    if max((max(ij) for ij in p),default=0)<=MAX_BERNSTEIN_DEGREE:
        B=bernstein(p,box)
        cap=min(cap,max(abs(v) for row in B for v in row))
    return cap


def bounds(chart):
    out={name:F(0) for name in ORDERS.values()}
    for key in ("upper","lower"):
        t,x,p=half(chart[key])
        for i in range(len(t)-1):
            for j in range(len(x)-1):
                box=t[i],t[i+1],x[j],x[j+1]
                for (a,b),name in ORDERS.items():
                    out[name]=max(out[name],abs_bound(derivative(p[i][j],a,b),box))
    return out


def verify_physical(data):
    keys(data,"schema L0 weight","physical regularity input")
    require(data["schema"]==SCHEMA,"unsupported physical regularity schema")
    L=rational(data["L0"])
    require(L>0,"L0 must be positive")
    w=data["weight"]
    if type(w) is dict and w.get("schema")==SOS_SCHEMA:
        report=verify_sos_weight(w)
        w=w["weight"]
    else:
        report=verify_weight(w)
    M=bounds(w["chart"])
    d=report["decay"]
    if report["shape"]=="flat":
        # |grad W| <= (1-t)^(d+1)*sqrt(C1sq).
        C1sq=((M["Pt"]+d*M["P"])**2+M["Ptx"]**2)/L**2
        lipschitz_sq=C1sq
        power=d+1
        H=global_H=None
        c2=False
    else:
        tau=rational(w["central_radius"])
        c2=True
        power=1
        if tau==1:
            C1sq=lipschitz_sq=H=global_H=F(0)
        else:
            A=1-tau
            C1sq=(A**2*M["Pt"]**2+M["Px"]**2/tau**2)/L**2
            lipschitz_sq=A**2*C1sq
            H=(M["Ptt"]*A**2+M["Ptx"]*A/tau
               +(M["Pxx"]+F(7,6)*M["Px"])/tau**2
               +M["Pt"]*A*max(F(2),1/tau))/L**2
            global_H=A**2*H
    return {"status":"reference-only-verified","kind":report["kind"],
            "chart_derivative_caps":{k:str(v) for k,v in M.items()},
            "gradient_decay_power":power,
            "gradient_bound_squared_coefficient":str(C1sq),
            "global_lipschitz_bound_squared":str(lipschitz_sq),
            "physical_C2_from_normalized_lemma":c2,
            "hessian_decay_power":2 if c2 else None,
            "hessian_bound_coefficient":str(H) if H is not None else None,
            "global_hessian_bound":str(global_H) if global_H is not None else None,
            "upstream_mapping_verified":False,"full_certificate_verified":False}


def main(argv):
    try:
        require(len(argv)==1,"provide exactly one normalized JSON file")
        with Path(argv[0]).open("rb") as f:
            raw=f.read(MAX_BYTES+1)
        require(len(raw)<=MAX_BYTES,"input byte budget exceeded")
        report=verify_physical(json.loads(raw,object_pairs_hook=unique))
    except (ValueError,ZeroDivisionError,OSError,RecursionError) as exc:
        print(json.dumps({"status":"rejected-or-unresolved","error":str(exc)}))
        return 2
    print(json.dumps(report,sort_keys=True))
    return 0


if __name__=="__main__":
    raise SystemExit(main(sys.argv[1:]))

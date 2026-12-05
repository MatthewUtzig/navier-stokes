#!/usr/bin/env python3
"""Scalable sufficient exact certificate for Hermitian interval coercivity."""
from fractions import Fraction as F
import json
import sys
from bernstein_cell_bound import require, rat, load
from bernstein_matrix_bound import negative_witness
from hermitian_phase_interval_psd import realification, complex_form

SCHEMA = "navier_stokes.hermitian_interval_diagonal_load.v1"


def bounded_rat(s):
    require(type(s) is str and len(s)<=48,"rational length cap")
    return rat(s)


def vector(raw,n,positive,label):
    require(type(raw) is list and len(raw)==n,f"invalid {label} length")
    v=tuple(map(bounded_rat,raw))
    require(all(x>0 if positive else x>=0 for x in v),f"invalid {label} sign")
    return v


def parse(data):
    require(type(data) is dict and set(data)=={
        "schema","dimension","entries","threshold","weights","diagonal_load"},
        "unexpected or missing fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    n=data["dimension"]
    require(type(n) is int and 1<=n<=16,"invalid dimension")
    threshold=bounded_rat(data["threshold"])
    entries=data["entries"]
    require(type(entries) is list and len(entries)==n*(n+1)//2,
            "incomplete upper triangle")
    boxes={}
    for e in entries:
        require(type(e) is list and len(e)==7,"invalid interval entry")
        i,j,r0,r1,m0,m1,g=e
        require(type(i) is int and type(j) is int and 0<=i<=j<n,
                "invalid upper-triangle index")
        require((i,j) not in boxes,"duplicate upper-triangle entry")
        r0,r1,m0,m1=map(bounded_rat,(r0,r1,m0,m1))
        require(r0<=r1 and m0<=m1,"reversed interval")
        if i==j:
            require(m0==m1==0,"Hermitian diagonal must be real")
            require(g is None or bounded_rat(g)==0,"diagonal radius must be zero")
            boxes[i,j]=(r0,F(0),F(0))
        else:
            a,b=(r1-r0)/2,(m1-m0)/2
            g=a+b if g is None else bounded_rat(g)
            require(g>=0 and g*g>=a*a+b*b,"insufficient radius upper bound")
            boxes[i,j]=((r0+r1)/2,(m0+m1)/2,g)
    require(data["weights"] is None or data["diagonal_load"] is None,
            "specify either weights or diagonal load, not both")
    weights=(F(1),)*n if data["weights"] is None else vector(
        data["weights"],n,True,"weights")
    explicit=None if data["diagonal_load"] is None else vector(
        data["diagonal_load"],n,False,"diagonal load")
    pairs=[(i,j) for i in range(n) for j in range(i,n)]
    center=tuple(boxes[p][:2] for p in pairs)
    radii=tuple(tuple(boxes[min(i,j),max(i,j)][2] for j in range(n))
                for i in range(n))
    d=explicit if explicit is not None else tuple(
        sum((radii[i][j]*weights[j] for j in range(n)),F(0))/weights[i]
        for i in range(n))
    return n,threshold,pairs,center,radii,d


def verify(data):
    n,threshold,pairs,center,radii,d=parse(data)
    base={"upstream_mapping_verified":False,"full_certificate_verified":False,
          "interval_provenance_verified":False,
          "diagonal_load":list(map(str,d)),
          "radius_upper_matrix":[list(map(str,row)) for row in radii]}
    comparison=tuple(tuple((d[i] if i==j else F(0))-radii[i][j]
                            for j in range(n)) for i in range(n))
    loaded=tuple((r-(d[i] if i==j else 0),m)
                 for (i,j),(r,m) in zip(pairs,center))
    good_comparison=negative_witness(comparison) is None
    good_loaded=negative_witness(realification(n,loaded,threshold)) is None
    if good_comparison and good_loaded:
        return dict(base,status="CERTIFIED",lower_bound=data["threshold"])
    # A failure of a sufficient lower bound is NOT a counterexample.
    # The center (with lower diagonal) is, however, an actual box member.
    v=negative_witness(realification(n,center,threshold))
    if v is not None:
        value=complex_form(n,center,threshold,v)
        require(value<0,"counterexample invariant failed")
        return dict(base,status="BOX_COUNTEREXAMPLE",
            center_entries=[[i,j,str(r),str(m)] for (i,j),(r,m) in zip(pairs,center)],
            vector=[[str(v[i]),str(v[n+i])] for i in range(n)],
            shifted_quadratic=str(value))
    return dict(base,status="INCONCLUSIVE",
                comparison_psd=good_comparison,loaded_center_psd=good_loaded)


def main():
    try:
        require(len(sys.argv)==2,"usage: checker certificate.json")
        r=verify(load(sys.argv[1]))
        print(json.dumps(r,sort_keys=True))
        return 0 if r["status"]=="CERTIFIED" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError) as e:
        print(json.dumps({"status":"REJECTED","reason":str(e),
                          "full_certificate_verified":False}))
        return 2


if __name__=="__main__":
    sys.exit(main())

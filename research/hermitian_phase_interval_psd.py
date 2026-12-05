#!/usr/bin/env python3
"""Exact robust Hermitian interval PSD via phase-quadrant/order corners."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial
import json
import sys
from bernstein_cell_bound import require, rat, load
from bernstein_matrix_bound import negative_witness, quadratic

SCHEMA = "navier_stokes.hermitian_phase_interval_psd.v1"


def phase_patterns(n):
    """All relevant strict phase sectors after fixing theta_0=0."""
    for tail in product(range(4),repeat=n-1):
        q = (0,)+tail
        for order in permutations(range(1,n)):
            rank = {i:k for k,i in enumerate((0,)+order)}
            quadrants = tuple((q[j]-q[i]-(rank[j]<rank[i]))%4
                for i in range(n) for j in range(i+1,n))
            yield q,order,quadrants


def parse(data):
    require(type(data) is dict and set(data) ==
            {"schema","dimension","entries","threshold","max_matrices"},
            "unexpected or missing fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    n,cap=data["dimension"],data["max_matrices"]
    require(type(n) is int and 1<=n<=4,"invalid dimension")
    require(type(cap) is int and 1<=cap<=384,"invalid matrix cap")
    threshold=rat(data["threshold"])
    entries=data["entries"]
    require(type(entries) is list and len(entries)==n*(n+1)//2,
            "incomplete upper triangle")
    boxes={}
    for e in entries:
        require(type(e) is list and len(e)==6,"invalid interval entry")
        i,j,r0,r1,m0,m1=e
        require(type(i) is int and type(j) is int and 0<=i<=j<n,
                "invalid upper-triangle index")
        require((i,j) not in boxes,"duplicate upper-triangle entry")
        r0,r1,m0,m1=map(rat,(r0,r1,m0,m1))
        require(r0<=r1 and m0<=m1,"reversed interval")
        require(i!=j or m0==m1==0,"Hermitian diagonal must be real")
        boxes[i,j]=(r0,r1,m0,m1)
    return n,cap,threshold,boxes


def endpoint(n,boxes,quadrants):
    """Actual admissible Hermitian endpoint in upper-triangle order."""
    a=[]
    k=0
    for i in range(n):
        for j in range(i,n):
            r0,r1,m0,m1=boxes[i,j]
            if i==j:
                a.append((r0,F(0)))
            else:
                q=quadrants[k]
                k+=1
                a.append((r0 if q in (0,3) else r1,
                          m1 if q in (0,1) else m0))
    return tuple(a)


def realification(n,entries,threshold):
    a=[[F(0)]*n for _ in range(n)]
    b=[[F(0)]*n for _ in range(n)]
    k=0
    for i in range(n):
        for j in range(i,n):
            r,m=entries[k]
            k+=1
            a[i][j]=a[j][i]=r-(threshold if i==j else 0)
            b[i][j]=m
            b[j][i]=-m
    return tuple(tuple(a[i][j] if k==0 else -b[i][j]
                       for k in range(2) for j in range(n)) for i in range(n))+\
           tuple(tuple(b[i][j] if k==0 else a[i][j]
                       for k in range(2) for j in range(n)) for i in range(n))


def complex_form(n,entries,threshold,v):
    """Independently compute real z* (H-threshold I) z from upper triangle."""
    x,y=v[:n],v[n:]
    k=0
    total=-threshold*sum((a*a for a in v),F(0))
    for i in range(n):
        for j in range(i,n):
            r,m=entries[k]
            k+=1
            if i==j:
                total+=r*(x[i]*x[i]+y[i]*y[i])
            else:
                total+=2*(r*(x[i]*x[j]+y[i]*y[j])-
                           m*(x[i]*y[j]-y[i]*x[j]))
    return total


def verify(data):
    n,cap,threshold,boxes=parse(data)
    total=4**(n-1)*factorial(n-1)
    base={"upstream_mapping_verified":False,"full_certificate_verified":False,
          "interval_provenance_verified":False,"phase_pattern_bound":total}
    checked=set()
    enumerated=0
    for quadrants,order,pairs in phase_patterns(n):
        a=endpoint(n,boxes,pairs)
        if a in checked:
            enumerated+=1
            continue
        if len(checked)==cap:
            return dict(base,status="INCONCLUSIVE",distinct_matrices=len(checked),
                        phase_patterns_enumerated=enumerated)
        checked.add(a)
        enumerated+=1
        real=realification(n,a,threshold)
        v=negative_witness(real)
        if v is not None:
            value=complex_form(n,a,threshold,v)
            require(value==quadratic(real,v) and value<0,"witness invariant failed")
            return dict(base,status="BOX_COUNTEREXAMPLE",distinct_matrices=len(checked),
                phase_patterns_enumerated=enumerated,
                phase_quadrants=list(quadrants),fractional_order=[0,*order],
                endpoint_entries=[[i,j,str(r),str(m)]
                    for (i,j),(r,m) in zip(
                        ((i,j) for i in range(n) for j in range(i,n)),a)],
                vector=[[str(v[i]),str(v[n+i])] for i in range(n)],
                shifted_quadratic=str(value))
    require(enumerated==total,"phase coverage invariant failed")
    return dict(base,status="CERTIFIED",distinct_matrices=len(checked),
                phase_patterns_enumerated=enumerated,lower_bound=data["threshold"])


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

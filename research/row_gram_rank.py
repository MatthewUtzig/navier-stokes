#!/usr/bin/env python3
"""Exact coefficient-rank audit for normalized Lean rowGram blocks."""
from fractions import Fraction as F
import json
import sys
from bernstein_cell_bound import require, rat, load

SCHEMA="navier_stokes.row_gram_rank.v1"


def label(raw):
    require(type(raw) is list and len(raw)==2 and
            all(type(x) is int and abs(x)<=10**9 for x in raw),"invalid label")
    return tuple(raw)


def polynomial(raw):
    require(type(raw) is list and len(raw)<=49,"invalid polynomial")
    p={}
    for term in raw:
        require(type(term) is list and len(term)==4,"invalid term")
        i,j,r,m=term
        require(type(i) is int and type(j) is int and 0<=i<=6 and 0<=j<=6,
                "invalid exponent")
        require((i,j) not in p,"duplicate monomial")
        p[i,j]=(rat(r),rat(m))
    return p


def parse(data):
    require(type(data) is dict and set(data)=={
        "schema","cell","tested_labels","blocks","rows"},"unexpected or missing fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    cell=data["cell"]
    require(type(cell) is list and len(cell)==4,"invalid cell")
    a,b,c,d=map(rat,cell)
    require(0<=a<b and 0<=c<d,"invalid IsCellBox order")
    labels=data["tested_labels"]
    require(type(labels) is list and 1<=len(labels)<=32,"invalid tested labels")
    labels=list(map(label,labels))
    require(len(set(labels))==len(labels),"duplicate tested label")
    blocks=data["blocks"]
    require(type(blocks) is list and len(blocks)==len(labels),"missing block")
    parsed={}
    nterms=0
    for block in blocks:
        require(type(block) is dict and set(block)=={"label","test_count","tests"},
                "invalid block fields")
        key=label(block["label"])
        require(key in labels and key not in parsed,"invalid or duplicate block label")
        n=block["test_count"]
        require(type(n) is int and 0<=n<=12,"invalid test count")
        require(type(block["tests"]) is list and len(block["tests"])==n,
                "incomplete tests")
        tests=[]
        for t in block["tests"]:
            require(type(t) is list and len(t)==3,"expected three vector components")
            polys=[polynomial(p) for p in t]
            nterms+=sum(map(len,polys))
            require(nterms<=512,"total term budget exceeded")
            tests.append(polys)
        parsed[key]=tests
    rows=data["rows"]
    require(type(rows) is list and 1<=len(rows)<=24,"invalid row count")
    expected={(key,j) for key,tests in parsed.items() for j in range(len(tests))}
    actual=[]
    for row in rows:
        require(type(row) is list and len(row)==3 and type(row[2]) is int,
                "invalid row")
        actual.append((label(row[:2]),row[2]))
    require(len(set(actual))==len(actual) and set(actual)==expected,
            "row labels/tests must be injective and onto declared test set")
    return parsed,actual


def rank_and_null(matrix,ncols):
    """Exact real row reduction; return rank and one nonzero null vector."""
    a=[list(row) for row in matrix]
    pivots=[]
    for j in range(ncols):
        r=len(pivots)
        k=next((k for k in range(r,len(a)) if a[k][j]),None)
        if k is None:
            continue
        a[r],a[k]=a[k],a[r]
        pivot=a[r][j]
        a[r]=[x/pivot for x in a[r]]
        for k in range(len(a)):
            if k!=r and a[k][j]:
                f=a[k][j]
                a[k]=[x-f*y for x,y in zip(a[k],a[r])]
        pivots.append(j)
    if len(pivots)==ncols:
        return len(pivots),None
    free=next(j for j in range(ncols) if j not in pivots)
    v=[F(0)]*ncols
    v[free]=F(1)
    for r,j in enumerate(pivots):
        v[j]=-a[r][free]
    require(all(sum((x*y for x,y in zip(row,v)),F(0))==0 for row in matrix),
            "null witness invariant failed")
    return len(pivots),tuple(v)


def coefficient_realification(tests):
    n=len(tests)
    keys=sorted({(c,i,j) for t in tests for c,p in enumerate(t) for i,j in p})
    re,im=[],[]
    for c,i,j in keys:
        values=[t[c].get((i,j),(F(0),F(0))) for t in tests]
        re.append(tuple(v[0] for v in values))
        im.append(tuple(v[1] for v in values))
    return tuple(r+tuple(-x for x in m) for r,m in zip(re,im))+\
           tuple(m+r for r,m in zip(re,im))


def verify(data):
    parsed,actual=parse(data)
    base={"upstream_mapping_verified":False,"full_certificate_verified":False,
          "row_count":len(actual)}
    ranks=[]
    for key,tests in parsed.items():
        n=len(tests)
        r,v=rank_and_null(coefficient_realification(tests),2*n)
        require(r%2==0,"complex rank invariant failed")
        ranks.append({"label":list(key),"test_count":n,"rank":r//2})
        if v is not None:
            # Re-embed the block witness in the supplied full row order.
            full=[[str(v[j]),str(v[n+j])] if k==key else ["0","0"]
                  for k,j in actual]
            return dict(base,status="DEPENDENT",block_ranks=ranks,
                        dependent_label=list(key),null_vector=full)
    return dict(base,status="CERTIFIED",block_ranks=ranks)


def main():
    try:
        require(len(sys.argv)==2,"usage: checker input.json")
        r=verify(load(sys.argv[1]))
        print(json.dumps(r,sort_keys=True))
        return 0 if r["status"]=="CERTIFIED" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError) as e:
        print(json.dumps({"status":"REJECTED","reason":str(e),
                          "full_certificate_verified":False}))
        return 2


if __name__=="__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Exact real-linear normalization of the Lean InRowRange predicate."""
from fractions import Fraction as F
import json
import sys
from bernstein_cell_bound import require, load
from row_gram_rank import label
from cell_gram_integrals import ZERO
from cell_elimination_residual import SCHEMA as ELIMINATION, ONE, matrix, evaluate

SCHEMA="navier_stokes.cell_row_range.v1"
TYPES=("accounted","unused","port","kappa","zeta")


def times_i(z):
    return -z[1],z[0]


def independent_columns(columns,n):
    """Pivot columns of the realification, retaining original generators."""
    a=[list(col) for col in zip(*(
        tuple(z[0] for z in v)+tuple(z[1] for z in v) for v in columns))]
    if not columns:
        return []
    piv=[]
    for j in range(len(columns)):
        r=len(piv)
        k=next((i for i in range(r,2*n) if a[i][j]),None)
        if k is None:
            continue
        a[k],a[r]=a[r],a[k]
        v=a[r][j]
        a[r]=[x/v for x in a[r]]
        for i in range(r+1,2*n):
            v=a[i][j]
            if v:
                a[i]=[x-v*y for x,y in zip(a[i],a[r])]
        piv.append(j)
    return piv


def build(data):
    require(type(data) is dict and set(data)=={
        "schema","elimination","coordinates","slaved_count","row_coefficients",
        "gauge_dirs","head_dirs"},"unexpected or missing fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    el=data["elimination"]
    require(type(el) is dict and el.get("schema")==ELIMINATION and el.get("constraints")==[],
            "expected elimination with empty complex constraints")
    n=el.get("dimension")
    require(type(n) is int and 1<=n<=12,"ambient dimension cap")
    coords=data["coordinates"]
    require(type(coords) is list and len(coords)==n and all(
        type(v) is str and v in TYPES for v in coords),"invalid coordinate partition")
    require(coords.count("kappa")==coords.count("zeta"),"inconsistent kappa/zeta count")
    ac=[i for i,t in enumerate(coords) if t=="accounted"]
    m=len(ac)
    s=data["slaved_count"]
    require(type(s) is int and 0<=s<=16,"slaved count cap")
    r=matrix(data["row_coefficients"],m,s)
    generators=[]
    names=[]
    def add(v,name,complex_parameter=False):
        x=[ZERO]*n
        for j,z in zip(ac,v):
            x[j]=z
        generators.append(tuple(x))
        names.append(name)
        if complex_parameter:
            generators.append(tuple(times_i(z) for z in x))
            names.append(name+":imag")
    for j in range(s):
        add(tuple(row[j] for row in r),"slaved:"+str(j))
    gauge=data["gauge_dirs"]
    require(type(gauge) is list and len(gauge)<=16,"gauge count cap")
    for j,v in enumerate(matrix(gauge,len(gauge),m)):
        add(v,"gauge:"+str(j),True)
    local=el.get("local_gram")
    require(type(local) is dict and type(local.get("resolved")) is list
            and len(local["resolved"])<=16,"invalid resolved declarations")
    require(all(type(v) is dict and "label" in v for v in local["resolved"]),
            "invalid resolved entry")
    labs=[label(v["label"]) for v in local["resolved"]]
    require(len(set(labs))==len(labs),"duplicate resolved labels")
    heads=data["head_dirs"]
    require(type(heads) is list and len(heads)==len(labs),"incomplete head directions")
    seen=set()
    for h in heads:
        require(type(h) is dict and set(h)=={"label","entries"},"invalid head direction")
        lab=label(h["label"])
        require(lab in labs and lab not in seen,"unknown or duplicate head direction")
        seen.add(lab)
        add(matrix([h["entries"]],1,m)[0],"head:"+str(lab),True)
    for j,t in enumerate(coords):
        if t=="accounted":
            continue
        col=tuple(ONE if i==j else ZERO for i in range(n))
        generators.append(col)
        names.append(t+":"+str(j))
        if t in ("unused","port"):
            generators.append(tuple(times_i(z) for z in col))
            names.append(t+":"+str(j)+":imag")
    require(len(generators)<=104,"generator count cap")
    piv=independent_columns(generators,n)
    basis=tuple(tuple(generators[j][i] for j in piv) for i in range(n))
    return el,basis,names,piv


def verify(data):
    el,basis,names,piv=build(data)
    result=evaluate(el,declared_real_basis=basis)
    return dict(result,declared_real_range_constructed=True,
                real_generator_count=len(names),real_range_dimension=len(piv),
                independent_generators=[names[j] for j in piv],
                source_subspace_verified=False,upstream_mapping_verified=False,
                full_certificate_verified=False)


def main():
    try:
        require(len(sys.argv)==2,"usage: checker certificate.json")
        result=verify(load(sys.argv[1]))
        print(json.dumps(result,sort_keys=True))
        return 0 if result["status"]=="CERTIFIED" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError,KeyError,TypeError) as e:
        print(json.dumps({"status":"REJECTED","reason":str(e),
                          "full_certificate_verified":False}))
        return 2


if __name__=="__main__":
    sys.exit(main())

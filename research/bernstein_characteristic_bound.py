#!/usr/bin/env python3
"""Exact characteristic-coefficient Bernstein PSD certificate (bounded).

Checks det(t I + A - lambda I) coefficients, not approximated eigenvalues.
Input schema: bernstein_matrix_bound. Conditional local reference only.
"""
from fractions import Fraction as F
import json
import sys

from bernstein_cell_bound import evaluate, load, power_to_bernstein, require
from bernstein_matrix_bound import (
    matrix_from_entries, negative_witness, parse, quadratic, split_all
)
from bernstein_principal_minor_bound import multiply


def add_scaled(out, p, scale=F(1)):
    for key, value in p.items():
        out[key] = out.get(key,F(0)) + scale*value
        if not out[key]:
            del out[key]


def matrix_product(a,b):
    n=len(a)
    out=[[{} for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                add_scaled(out[i][j],multiply(a[i][k],b[k][j]))
    return out


def characteristic_coefficients(a):
    """Return e_1,...,e_n by Newton identities over Q[x,y]."""
    n=len(a)
    power=a
    traces=[]
    for k in range(1,n+1):
        trace={}
        for i in range(n):
            add_scaled(trace,power[i][i])
        traces.append(trace)
        if k<n:
            power=matrix_product(power,a)
    e=[{(0,0):F(1)}]
    for k in range(1,n+1):
        p={}
        for j in range(1,k+1):
            add_scaled(p,multiply(e[k-j],traces[j-1]),F((-1)**(j-1),k))
        e.append(p)
    return e[1:]


def verify(data):
    n,pairs,polys,depth_cap,cell_cap=parse(data)
    require(all(n*i<=12 and n*j<=12 for p in polys.values() for i,j in p),
            "characteristic polynomial degree cap")
    a=[[polys[tuple(sorted((i,j)))] for j in range(n)] for i in range(n)]
    coeffs=characteristic_coefficients(a)
    root=tuple(power_to_bernstein(p) for p in coeffs)
    todo=[(root,0,F(0),F(0),F(1))]
    visited=leaves=unknown=0
    base={"upstream_mapping_verified":False,"full_certificate_verified":False,
          "characteristic_coefficients":n}
    while todo and visited<cell_cap:
        grids,d,x,y,h=todo.pop()
        visited+=1
        if all(v>=0 for g in grids for row in g for v in row):
            leaves+=1
            continue
        for i,xx in ((0,x),(-1,x+h)):
            for j,yy in ((0,y),(-1,y+h)):
                for g,p in zip(grids,coeffs):
                    if g[i][j]<0:
                        require(evaluate(p,xx,yy)==g[i][j],"coefficient corner invariant")
                        m=matrix_from_entries(n,pairs,
                            (evaluate(polys[pair],xx,yy) for pair in pairs))
                        v=negative_witness(m)
                        require(v is not None,"negative coefficient without witness")
                        value=quadratic(m,v)
                        require(value<0,"invalid negative witness")
                        return dict(base,status="COUNTEREXAMPLE",visited=visited,
                                    point=list(map(str,(xx,yy))),
                                    vector=list(map(str,v)),shifted_quadratic=str(value))
        if d==depth_cap:
            unknown+=1
            continue
        ll,lu,rl,ru=split_all(grids)
        k=h/2
        todo.extend([(ru,d+1,x+k,y+k,k),(rl,d+1,x+k,y,k),
                     (lu,d+1,x,y+k,k),(ll,d+1,x,y,k)])
    if todo or unknown:
        return dict(base,status="INCONCLUSIVE",visited=visited,
                    certified_leaves=leaves,unresolved_cells=unknown+len(todo))
    return dict(base,status="CERTIFIED",visited=visited,
                certified_leaves=leaves,lower_bound=data["threshold"])


def main():
    try:
        require(len(sys.argv)==2,"usage: checker input.json")
        result=verify(load(sys.argv[1]))
        print(json.dumps(result,sort_keys=True))
        return 0 if result["status"]=="CERTIFIED" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError) as exc:
        print(json.dumps({"status":"REJECTED","reason":str(exc),
                          "full_certificate_verified":False}))
        return 2


if __name__=="__main__":
    sys.exit(main())

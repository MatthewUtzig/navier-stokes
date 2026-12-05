#!/usr/bin/env python3
"""Exact normalized band/row elimination residual on a declared linear kernel."""
from fractions import Fraction as F
from functools import lru_cache
import json
import sys
from bernstein_cell_bound import require, rat, load
from bernstein_matrix_bound import negative_witness, quadratic
from hermitian_phase_interval_psd import realification, complex_form
from row_gram_rank import label
from row_gram_interval_margin import moment
from cell_gram_integrals import (ZERO, plus, mul, conj, scale, addpoly, turned,
                                 fields, upper, verify as gram_verify)

SCHEMA="navier_stokes.cell_elimination_residual.v1"
ONE=(F(1),F(0))


def sub(a,b):
    return plus(a,scale(b,-1))


def div(a,b):
    d=b[0]*b[0]+b[1]*b[1]
    require(d>0,"zero complex divisor")
    return scale(mul(a,conj(b)),1/d)


def csum(v):
    r=ZERO
    for x in v:
        r=plus(r,x)
    return r


def adj(a):
    return tuple(tuple(conj(v) for v in col) for col in zip(*a))


def mm(a,b):
    return tuple(tuple(csum(mul(x,y) for x,y in zip(row,col))
                       for col in zip(*b)) for row in a)


def matrix(raw,m,n):
    require(type(raw) is list and len(raw)==m,"invalid matrix rows")
    out=[]
    for row in raw:
        require(type(row) is list and len(row)==n,"invalid matrix columns")
        require(all(type(z) is list and len(z)==2 for z in row),"invalid complex entry")
        out.append(tuple(tuple(map(rat,z)) for z in row))
    return tuple(out)


def hermitian(raw,n):
    vals=upper(raw,n)
    a=[[ZERO]*n for _ in range(n)]
    for (i,j),v in zip(((i,j) for i in range(n) for j in range(i,n)),vals):
        a[i][j]=v
        a[j][i]=conj(v)
    return tuple(map(tuple,a))


def identity(n):
    return tuple(tuple(ONE if i==j else ZERO for j in range(n)) for i in range(n))


def rref(a,n):
    a=[list(row) for row in a]
    piv=[]
    for j in range(n):
        r=len(piv)
        k=next((k for k in range(r,len(a)) if a[k][j]!=ZERO),None)
        if k is None:
            continue
        a[k],a[r]=a[r],a[k]
        x=a[r][j]
        a[r]=[div(v,x) for v in a[r]]
        for k in range(len(a)):
            if k!=r and a[k][j]!=ZERO:
                x=a[k][j]
                a[k]=[sub(v,mul(x,w)) for v,w in zip(a[k],a[r])]
        piv.append(j)
    return a,piv


def kernel(a,n):
    r,piv=rref(a,n)
    free=[j for j in range(n) if j not in piv]
    b=[[ZERO]*len(free) for _ in range(n)]
    for k,j in enumerate(free):
        b[j][k]=ONE
        for i,l in enumerate(piv):
            b[l][k]=scale(r[i][j],-1)
    b=tuple(map(tuple,b))
    require(all(v==ZERO for row in mm(a,b) for v in row),"kernel invariant")
    return b,len(free)


def inverse(a):
    n=len(a)
    e=identity(n)
    r,piv=rref(tuple(x+y for x,y in zip(a,e)),n)
    require(len(piv)==n,"singular rowFull")
    inv=tuple(tuple(row[n:]) for row in r)
    require(mm(a,inv)==e and mm(inv,a)==e,"inverse invariant")
    return inv


def combine(f,b):
    """Restrict linear polynomial fields to columns of the exact kernel basis."""
    n=len(f)
    k=len(f[0])
    out=[]
    for col in zip(*b):
        row=[]
        for j in range(k):
            p={}
            for i in range(n):
                if col[i]!=ZERO:
                    addpoly(p,f[i][j],col[i])
            row.append({key:v for key,v in p.items() if v!=ZERO})
        out.append(tuple(row))
    return tuple(out)


def poly_diff(p,q,w):
    out=dict(p)
    addpoly(out,q,(-w,F(0)))
    return {k:v for k,v in out.items() if v!=ZERO}


def evaluate(data, *, declared_real_basis=None):
    require(type(data) is dict and set(data)=={
        "schema","local_gram","dimension","constraints","left_residual",
        "potential_kept","pairing_kept","top","row_map","band_fields"},
        "unexpected or missing fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    n=data["dimension"]
    require(type(n) is int and 1<=n<=12,"ambient dimension cap")
    local=data["local_gram"]
    lg=gram_verify(local)
    base={"full_certificate_verified":False,"upstream_mapping_verified":False,
          "source_subspace_verified":False}
    if lg["status"]!="CERTIFIED":
        return dict(base,status="FAILED",failed_gate="local_gram",local_result=lg)
    rown=len(local["row_gram"]["rows"])
    cell=tuple(map(rat,local["row_gram"]["cell"]))
    r0,r1,z0,z1=cell
    a,b,d=(r0+r1)/2,(r1-r0)/2,(z1-z0)/2
    az=local["azimuth_order"]
    s=rat(local["band_slack"])
    constraints=data["constraints"]
    require(type(constraints) is list and len(constraints)<=24,"constraint count cap")
    e=matrix(constraints,len(constraints),n)
    real_coordinates=declared_real_basis is not None
    if real_coordinates:
        require(not e,"real range requires empty complex constraints")
        basis=declared_real_basis
        require(len(basis)==n and all(len(row)==len(basis[0]) for row in basis),
                "invalid real range basis")
        k=len(basis[0])
        require(k<=2*n,"real basis dimension cap")
    else:
        basis,k=kernel(e,n)
    kept=tuple(hermitian(data[key],n) for key in
               ("potential_kept","pairing_kept","top","left_residual"))
    net=tuple(tuple(sub(plus(kept[0][i][j],kept[1][i][j]),
                         plus(kept[2][i][j],kept[3][i][j])) for j in range(n)) for i in range(n))
    rowmap=matrix(data["row_map"],rown,n)
    rowfull=hermitian(local["row_full"],rown)
    inv=inverse(rowfull)
    rhs=mm(rowmap,basis)
    qmat=[list(row) for row in rhs]
    h=mm(mm(adj(basis),net),basis) if k else ()
    delta=[list(row) for row in h]
    bands={label(x["label"]):x for x in local["band"]}
    raw=data["band_fields"]
    require(type(raw) is list and len(raw)==len(bands),"incomplete band source list")
    seen=set()
    count=0
    operations=0

    @lru_cache(maxsize=None)
    def mom(i,j):
        return b*d*(a*moment(i)+b*moment(i+1))*moment(j)

    def pair(p,q):
        nonlocal operations
        operations+=len(p)*len(q)
        require(operations<=60000,"pair-product cap")
        return csum(scale(mul(conj(v),w),mom(i+l,j+m))
                    for (i,j),v in p.items() for (l,m),w in q.items())

    for x in raw:
        require(type(x) is dict and set(x)=={"label","potential_source","pairing_source","band_map"},
                "invalid band source fields")
        lab=label(x["label"])
        require(lab in bands and lab not in seen,"unknown or duplicate band label")
        seen.add(lab)
        p,c,g=(fields(x[key],n,12) for key in ("potential_source","pairing_source","band_map"))
        count+=sum(len(q) for f in (p,c,g) for row in f for q in row)
        require(count<=1024,"source coefficient cap")
        source=[]
        for i in range(n):
            row=[]
            for j in range(12):
                q=dict(p[i][j])
                addpoly(q,c[i][j],ONE)
                row.append(q)
            source.append(tuple(row))
        mode=lab[0]*az
        t=tuple(turned(row,mode,cell) for row in combine(source,basis))
        g=combine(g,basis)
        br=bands[lab]
        v=tuple(turned(row,mode,cell) for row in fields(br["fields"],rown,12))
        w=tuple(map(rat,br["weights"][:9]))
        err=tuple(tuple(poly_diff(t[i][j],g[i][j],w[j]) for j in range(9)) for i in range(k))
        if s==0:
            for i,row in enumerate(err):
                for j,q in enumerate(row):
                    if q:
                        mon,coef=next(iter(q.items()))
                        return dict(base,status="FAILED",failed_gate="slack_zero",
                            label=list(lab),kernel_column=i,channel=j,
                            nonzero_monomial=list(mon),coefficient=list(map(str,coef)))
        for i in range(k):
            for j in range(k):
                v0=ZERO
                for l in range(9):
                    v0=plus(v0,scale(pair(g[i][l],g[j][l]),w[l]))
                    v0=sub(v0,plus(pair(g[i][l],t[j][l]),pair(t[i][l],g[j][l])))
                    if s:
                        v0=sub(v0,scale(pair(err[i][l],err[j][l]),1/(w[l]*s)))
                delta[i][j]=plus(delta[i][j],v0)
        for i in range(rown):
            for j in range(k):
                qmat[i][j]=sub(qmat[i][j],csum(pair(v[i][l],g[j][l]) for l in range(9)))
    require(seen==set(bands),"missing band source")
    if not k:
        return dict(base,status="CERTIFIED",kernel_dimension=0,pair_products=operations,
                    vacuous_residual=True)
    extra=mm(mm(adj(qmat),inv),qmat)
    h=tuple(tuple(plus(delta[i][j],extra[i][j]) for j in range(k)) for i in range(k))
    require(h==adj(h),"Hermitian residual invariant")
    vals=tuple(h[i][j] for i in range(k) for j in range(i,k))
    real=(tuple(tuple(v[0] for v in row) for row in h) if real_coordinates
          else realification(k,vals,F(0)))
    v=negative_witness(real)
    out=dict(base,kernel_dimension=k,real_coordinates=real_coordinates,pair_products=operations,
        residual_margin_upper_triangle=[[i,j,str(h[i][j][0]),str(h[i][j][1])]
                                        for i in range(k) for j in range(i,k)])
    if v is None:
        return dict(out,status="CERTIFIED",normalized_gates=["local_gram","slack_zero","residual_value_le"])
    val=quadratic(real,v) if real_coordinates else complex_form(k,vals,F(0),v)
    require(val==quadratic(real,v) and val<0,"negative witness invariant")
    z=tuple((v[i],F(0) if real_coordinates else v[k+i]) for i in range(k))
    x=tuple(csum(mul(b,zj) for b,zj in zip(row,z)) for row in basis)
    require(all(csum(mul(b,z) for b,z in zip(row,x))==ZERO for row in e),"lifted witness outside kernel")
    return dict(out,status="FAILED",failed_gate="residual_value_le",
                witness=[list(map(str,z)) for z in x],quadratic_value=str(val),
                **({"real_basis_coefficients":list(map(str,v))} if real_coordinates else {}))


def verify(data):
    return evaluate(data)


def main():
    try:
        require(len(sys.argv)==2,"usage: checker certificate.json")
        result=verify(load(sys.argv[1]))
        print(json.dumps(result,sort_keys=True))
        return 0 if result["status"]=="CERTIFIED" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError) as e:
        print(json.dumps({"status":"REJECTED","reason":str(e),
                          "full_certificate_verified":False}))
        return 2


if __name__=="__main__":
    sys.exit(main())

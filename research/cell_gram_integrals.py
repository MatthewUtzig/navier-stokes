#!/usr/bin/env python3
"""Exact rational reconstruction of normalized row, tail and turned-band Gram gates."""
from fractions import Fraction as F
import json
import sys
from functools import lru_cache
from bernstein_cell_bound import require, rat, load
from bernstein_matrix_bound import negative_witness, quadratic
from hermitian_phase_interval_psd import realification, complex_form
from row_gram_rank import label, polynomial, parse as parse_rank, verify as rank_verify
from row_gram_interval_margin import moment

SCHEMA = "navier_stokes.cell_gram_integrals.v1"
ZERO = (F(0), F(0))


def plus(a,b):
    return a[0]+b[0], a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def scale(a,t):
    return a[0]*t, a[1]*t


def conj(a):
    return a[0], -a[1]


def positive(raw):
    x=rat(raw)
    require(x>0,"nonpositive Gram denominator")
    return x


def fields(raw,n,k):
    require(type(raw) is list and len(raw)==n,"incomplete row field list")
    out=[]
    for row in raw:
        require(type(row) is list and len(row)==k,"incomplete field components")
        out.append(tuple(polynomial(p) for p in row))
    return tuple(out)


def upper(raw,n):
    require(type(raw) is list and len(raw)==n*(n+1)//2,"incomplete matrix")
    out={}
    for e in raw:
        require(type(e) is list and len(e)==4,"invalid entry")
        i,j,re,im=e
        require(type(i) is int and type(j) is int and 0<=i<=j<n
                and (i,j) not in out,"invalid or duplicate upper index")
        v=rat(re),rat(im)
        require(i!=j or v[1]==0,"nonreal diagonal")
        out[i,j]=v
    return tuple(out[i,j] for i in range(n) for j in range(i,n))


def addpoly(p,q,coef,shift=0):
    for (i,j),v in q.items():
        key=i+shift,j
        p[key]=plus(p.get(key,ZERO),mul(coef,v))


def turned(row,n,cell):
    """Lean turnedVec using the explicitly inverted complex turnMatrix."""
    require(n not in (-1,0,1),"singular turnMatrix")
    t=F(1,1-n*n)
    # conjugate inverse, rows b, columns j//3
    mat=(((F(0),-n*t),(t,F(0)),ZERO),
         ((-t,F(0)),(F(0),-n*t),ZERO),
         (ZERO,ZERO,(F(0),F(1,n))))
    a,b=(cell[0]+cell[1])/2,(cell[1]-cell[0])/2
    result=[]
    for j in range(9):
        p=dict(row[j])
        if j%3==1:
            for k in range(3):
                c=mat[k][j//3]
                if c!=ZERO:
                    addpoly(p,row[9+k],scale(c,a))
                    addpoly(p,row[9+k],scale(c,b),1)
        result.append({k:v for k,v in p.items() if v!=ZERO})
    return tuple(result)


def verify(data):
    require(type(data) is dict and set(data)=={
        "schema","row_gram","azimuth_order","resolved","band",
        "row_weights","row_weight","row_full","band_slack"},"invalid fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    rg=data["row_gram"]
    blocks,rows=parse_rank(rg)
    n=len(rows)
    require(n<=12,"matrix dimension cap")
    cell=tuple(map(rat,rg["cell"]))
    az=data["azimuth_order"]
    require(type(az) is int and 1<=az<=10**6,"invalid azimuth order")
    rw,rf=upper(data["row_weight"],n),upper(data["row_full"],n)
    slack=rat(data["band_slack"])
    require(0<=slack<1,"invalid band slack")
    weights={}
    for e in data["row_weights"] if type(data["row_weights"]) is list else ():
        require(type(e) is dict and set(e)=={"label","test_weight","leak_weight"},
                "invalid row weight")
        k=label(e["label"])
        require(k in blocks and k not in weights,"unknown or duplicate row label")
        weights[k]=positive(e["test_weight"]),positive(e["leak_weight"])
    require(set(weights)==set(blocks),"missing row weights")
    resolved,band={},{}
    count=sum(len(p) for tests in blocks.values() for test in tests for p in test)
    for kind,dst,keys,k in (
            ("resolved",resolved,{"label","strain_cost","vel_cost","fields"},12),
            ("band",band,{"label","weights","fields"},12)):
        raw=data[kind]
        require(type(raw) is list and len(raw)<=16,"invalid label group")
        for e in raw:
            require(type(e) is dict and set(e)==keys,"invalid label entry")
            key=label(e["label"])
            require(key not in dst,"duplicate label")
            f=fields(e["fields"],n,k)
            count+=sum(len(p) for row in f for p in row)
            require(count<=1024,"total coefficient cap")
            if kind=="resolved":
                dst[key]=(positive(e["strain_cost"]),positive(e["vel_cost"]),f)
            else:
                w=e["weights"]
                require(type(w) is list and len(w)==12,"incomplete band weights")
                w=tuple(map(rat,w))
                require(all(x>0 for x in w[:9]) and all(x>=0 for x in w[9:]),
                        "invalid band weights")
                dst[key]=(w,tuple(turned(row,key[0]*az,cell) for row in f))
    require(set(blocks)<=set(resolved),"tested labels not resolved")
    require(not(set(resolved)&set(band)),"resolved/band overlap")
    for group in (blocks,resolved,band):
        require(all((-i,-j) in group for i,j in group),"missing negated label")
    require(cell[0]!=0 or all(i==0 for i,j in resolved),"invalid axis resolved label")
    a,b,d=(cell[0]+cell[1])/2,(cell[1]-cell[0])/2,(cell[3]-cell[2])/2

    @lru_cache(maxsize=None)
    def mom(i,j,radial):
        return b*d*moment(j)*(a*moment(i)+b*moment(i+1) if radial else moment(i))

    operations=0
    def pair(p,q,radial):
        nonlocal operations
        operations+=len(p)*len(q)
        require(operations<=60000,"pair-product cap")
        out=ZERO
        for (i,j),v in p.items():
            for (k,l),w in q.items():
                out=plus(out,scale(mul(conj(v),w),mom(i+k,j+l,radial)))
        return out

    def weighted_pair(f,g,radial,ws):
        out=ZERO
        for p,q,w in zip(f,g,ws):
            out=plus(out,scale(pair(p,q,radial),w))
        return out

    gram,needed,bandgram=[],[],[]
    for i,(lab,ix) in enumerate(rows):
        for j in range(i,n):
            lab2,jx=rows[j]
            g=weighted_pair(blocks[lab][ix],blocks[lab][jx],True,(F(1),)*3) if lab==lab2 else ZERO
            gram.append(g)
            tw,lw=weights[lab]
            total=scale(g,1/tw+1/lw)
            for sc,vc,f in resolved.values():
                total=plus(total,weighted_pair(f[i],f[j],cell[0]==0,(1/sc,)*9+(1/vc,)*3))
            needed.append(total)
            bg=ZERO
            for w,f in band.values():
                bg=plus(bg,weighted_pair(f[i],f[j],True,tuple(1/x for x in w[:9])))
            bandgram.append(bg)
    def diff(x,y):
        return tuple(plus(a,scale(b,-1)) for a,b in zip(x,y))
    def serialize(x):
        return [[i,j,str(v[0]),str(v[1])] for (i,j),v in zip(
                ((i,j) for i in range(n) for j in range(i,n)),x)]
    base={"full_certificate_verified":False,"upstream_mapping_verified":False,
          "normalized_cell_gram":serialize(gram),"required_row_weight":serialize(needed),
          "band_gram":serialize(bandgram),"pair_products":operations}
    rank=rank_verify(rg)
    if rank["status"]!="CERTIFIED":
        return dict(base,status="FAILED",failed_gate="gram_pos",
                    null_vector=rank["null_vector"])
    for gate,mat in (("weight_dominates",diff(rw,needed)),
                      ("row_full_dominates",diff(diff(rf,rw),tuple(scale(v,1/(1-slack)) for v in bandgram)))):
        re=realification(n,mat,F(0))
        v=negative_witness(re)
        if v is not None:
            val=complex_form(n,mat,F(0),v)
            require(val==quadratic(re,v) and val<0,"witness invariant")
            return dict(base,status="FAILED",failed_gate=gate,
                        witness=[[str(v[i]),str(v[n+i])] for i in range(n)],
                        quadratic_value=str(val))
    return dict(base,status="CERTIFIED",normalized_gates=[
                "gram_pos","weight_dominates","row_weight_pos","row_full_dominates"])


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

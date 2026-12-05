#!/usr/bin/env python3
"""Rational congruence reconstruction of Lean lowSlotForm, one mode block."""
import json
import sys
from fractions import Fraction as F
from functools import lru_cache
from bernstein_cell_bound import load, rat, require
from row_gram_rank import polynomial

SCHEMA="navier_stokes.cell_rational_low_slot.v1"


def moment(lo,hi,k):
    return (hi**(k+1)-lo**(k+1))/(k+1)


def pair(lo,hi,p,q,k=0):
    return sum((a*b*moment(lo,hi,i+j+k)
                for i,a in enumerate(p) for j,b in enumerate(q)),F(0))


def monic(lo,hi,degree,weight):
    """Unique monic orthogonal sequence for weight x**weight."""
    p=[]
    h=[]
    for j in range(degree+1):
        a=[F(0)]*j+[F(1)]
        for v,norm in zip(p,h):
            c=pair(lo,hi,a,v,weight)/norm
            for i,b in enumerate(v):
                a[i]-=c*b
        norm=pair(lo,hi,a,a,weight)
        require(norm>0 and a[-1]==1,"orthogonal basis invariant")
        require(all(pair(lo,hi,a,b,weight)==0 for b in p),"orthogonality invariant")
        p.append(tuple(a))
        h.append(norm)
    return tuple(p),tuple(h)


def slots(q):
    return [(c,j,l) for c in range(12)
            for j in range(q+1 if c<9 else q)
            for l in range(q+1 if c<9 else q)]


def sparse_claim(raw,n):
    require(type(raw) is list and len(raw)<=n*(n+1)//2,"invalid claimed form")
    result={}
    for entry in raw:
        require(type(entry) is list and len(entry)==4,"invalid claimed entry")
        i,j,re,im=entry
        require(type(i) is int and type(j) is int and 0<=i<=j<n
                and (i,j) not in result,"invalid claimed index")
        v=(rat(re),rat(im))
        require(v!=(0,0) and (i!=j or v[1]==0),"noncanonical sparse entry")
        result[i,j]=v
    return result


def verify(data):
    require(type(data) is dict and set(data)=={
        "schema","cell","degree","local_matrix","scaled_form"},"invalid fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    raw=data["cell"]
    require(type(raw) is list and len(raw)==4,"invalid cell")
    r1,r2,z1,z2=map(rat,raw)
    require(0<=r1<r2 and 0<=z1<z2,"invalid cell bounds")
    q=data["degree"]
    require(type(q) is int and 1<=q<=4,"degree cap")
    rp,rh=monic(r1,r2,q,int(r1==0))
    zp,zh=monic(z1,z2,q,0)
    ss=slots(q)
    claim=sparse_claim(data["scaled_form"],len(ss))
    raw=data["local_matrix"]
    require(type(raw) is list and len(raw)<=78,"invalid upper triangle")
    a={}
    term_count=0
    for entry in raw:
        require(type(entry) is list and len(entry)==3,"invalid local matrix entry")
        i,j,terms=entry
        require(type(i) is int and type(j) is int and 0<=i<=j<12
                and (i,j) not in a,"invalid matrix channel")
        p=polynomial(terms)
        term_count+=len(p)
        require(term_count<=256,"term budget exceeded")
        require(i!=j or all(v[1]==0 for v in p.values()),"nonreal diagonal")
        require(p and all(v!=(0,0) for v in p.values()),"noncanonical sparse polynomial")
        a[i,j]=p
    @lru_cache(maxsize=None)
    def radial(i,j,k):
        return pair(r1,r2,rp[i],rp[j],k+1)
    @lru_cache(maxsize=None)
    def height(i,j,k):
        return pair(z1,z2,zp[i],zp[j],k)
    calc={}
    for i,(c,j,l) in enumerate(ss):
        for u in range(i,len(ss)):
            d,m,n=ss[u]
            p=a.get((c,d))
            if p is None:
                continue
            re=im=F(0)
            for (k,t),(ar,ai) in p.items():
                v=radial(j,m,k)*height(l,n,t)
                re+=ar*v
                im+=ai*v
            if re or im:
                calc[i,u]=re,im
    base={"full_certificate_verified":False,"upstream_mapping_verified":False,
          "leaf_matrix_bound_verified":False,"mode_block_dimension":len(ss),
          "radial_monic":[list(map(str,p)) for p in rp],
          "height_monic":[list(map(str,p)) for p in zp],
          "slot_scale_squared":[str(rh[j]*zh[l]) for c,j,l in ss]}
    for k in sorted(set(calc)|set(claim)):
        a,b=calc.get(k,(F(0),F(0))),claim.get(k,(F(0),F(0)))
        if a!=b:
            return dict(base,status="FAILED",failed_gate="scaled_low_slot_form",
                        entry=list(k),computed=list(map(str,a)),claimed=list(map(str,b)))
    return dict(base,status="CERTIFIED",nonzero_entries=len(calc))


def main():
    try:
        require(len(sys.argv)==2,"usage: checker certificate.json")
        r=verify(load(sys.argv[1]))
        print(json.dumps(r,sort_keys=True))
        return 0 if r["status"]=="CERTIFIED" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError,KeyError,TypeError) as e:
        print(json.dumps({"status":"REJECTED","reason":str(e),"full_certificate_verified":False}))
        return 2

if __name__=="__main__":
    sys.exit(main())

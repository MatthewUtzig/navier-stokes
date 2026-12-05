#!/usr/bin/env python3
"""Verified lower Gram eigenvalue bound from a complex interval coefficient minor."""
from fractions import Fraction as F
import json
import sys
from bernstein_cell_bound import require, rat, load

SCHEMA="navier_stokes.row_gram_interval_margin.v1"
ZERO=(F(0),F(0))


def qrat(s):
    require(type(s) is str and len(s)<=48,"rational length cap")
    return rat(s)


def slot(v,dr,dz):
    require(type(v) is list and len(v)==3 and
            all(type(x) is int for x in v),"invalid coefficient slot")
    c,i,j=v
    require(0<=c<3 and 0<=i<=dr and 0<=j<=dz,"coefficient slot out of range")
    return c,i,j


def parse(data):
    require(type(data) is dict and set(data)=={
        "schema","cell","label","degrees","columns","witness_rows","left_inverse"},
        "unexpected or missing fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    cell=data["cell"]
    require(type(cell) is list and len(cell)==4,"invalid cell")
    cell=tuple(map(qrat,cell))
    require(0<=cell[0]<cell[1] and 0<=cell[2]<cell[3],"invalid cell order")
    label=data["label"]
    require(type(label) is list and len(label)==2 and all(
        type(x) is int and abs(x)<=10**9 for x in label),"invalid label")
    deg=data["degrees"]
    require(type(deg) is list and len(deg)==2 and all(
        type(x) is int and 0<=x<=6 for x in deg),"invalid degrees")
    dr,dz=deg
    cols=data["columns"]
    require(type(cols) is list and 1<=len(cols)<=12,"invalid column count")
    n=len(cols)
    parsed=[]
    count=0
    for col in cols:
        require(type(col) is list,"invalid column")
        p={}
        for t in col:
            require(type(t) is list and len(t)==7,"invalid coefficient interval")
            k=slot(t[:3],dr,dz)
            require(k not in p,"duplicate coefficient slot")
            a,b,c,d=map(qrat,t[3:])
            require(a<=b and c<=d,"reversed interval")
            p[k]=((a,b),(c,d))
            count+=1
            require(count<=512,"coefficient budget exceeded")
        parsed.append(p)
    witness=data["witness_rows"]
    require(type(witness) is list and len(witness)==n,"invalid witness row count")
    witness=[slot(v,dr,dz) for v in witness]
    require(len(set(witness))==n,"duplicate witness row")
    a=data["left_inverse"]
    require(type(a) is list and len(a)==n,"invalid inverse row count")
    inv=[]
    for row in a:
        require(type(row) is list and len(row)==n,"invalid inverse column count")
        out=[]
        for z in row:
            require(type(z) is list and len(z)==2,"invalid complex inverse entry")
            out.append(tuple(map(qrat,z)))
        inv.append(out)
    minor=[[p.get(k,(ZERO,ZERO)) for p in parsed] for k in witness]
    return cell,dr,dz,minor,inv


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def neg(x):
    return -x[1],-x[0]


def scale(x,c):
    a,b=x[0]*c,x[1]*c
    return min(a,b),max(a,b)


def cmul(a,z):
    x,y=a
    r,m=z
    return add(scale(r,x),neg(scale(m,y))),add(scale(r,y),scale(m,x))


def abs_upper(x):
    return max(abs(x[0]),abs(x[1]))


def residual_upper(b,m):
    n=len(b)
    rows=[]
    for i in range(n):
        total=F(0)
        for j in range(n):
            r,s=ZERO,ZERO
            for k in range(n):
                u,v=cmul(b[i][k],m[k][j])
                r,s=add(r,u),add(s,v)
            e=F(int(i==j))
            total+=abs_upper(add((e,e),neg(r)))+abs_upper(s)
        rows.append(total)
    return max(rows)


def moment(k):
    return F(0) if k%2 else F(2,k+1)


def inverse(a):
    n=len(a)
    v=[list(row)+[F(int(i==j)) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        k=next((k for k in range(j,n) if v[k][j]),None)
        require(k is not None,"singular moment matrix")
        v[j],v[k]=v[k],v[j]
        p=v[j][j]
        v[j]=[x/p for x in v[j]]
        for k in range(n):
            if k!=j and v[k][j]:
                p=v[k][j]
                v[k]=[x-p*y for x,y in zip(v[k],v[j])]
    inv=[row[n:] for row in v]
    require(all(sum((a[i][k]*inv[k][j] for k in range(n)),F(0))==int(i==j)
                for i in range(n) for j in range(n)),"inverse invariant failed")
    return inv


def norm_inf(a):
    return max(sum(map(abs,row)) for row in a)


def moment_lower(cell,dr,dz):
    r0,r1,z0,z1=cell
    a,b,d=(r0+r1)/2,(r1-r0)/2,(z1-z0)/2
    mr=[[a*moment(i+j)+b*moment(i+j+1) for j in range(dr+1)]
        for i in range(dr+1)]
    mz=[[moment(i+j) for j in range(dz+1)] for i in range(dz+1)]
    return b*d/(norm_inf(inverse(mr))*norm_inf(inverse(mz)))


def verify(data):
    cell,dr,dz,m,b=parse(data)
    q=residual_upper(b,m)
    ell=max(sum(abs(r)+abs(s) for r,s in row) for row in b)
    base={"upstream_mapping_verified":False,"full_certificate_verified":False,
          "interval_provenance_verified":False,"label":data["label"],
          "residual_inf_upper":str(q),"left_inverse_inf_upper":str(ell)}
    if q>=1 or ell<=0:
        return dict(base,status="INCONCLUSIVE")
    mu=moment_lower(cell,dr,dz)
    sigma2=(1-q)**2/(len(b)*ell**2)
    gamma=mu*sigma2
    require(gamma>0,"nonpositive lower bound invariant")
    return dict(base,status="CERTIFIED",moment_eigenvalue_lower=str(mu),
                coefficient_singular_value_squared_lower=str(sigma2),
                gram_eigenvalue_lower=str(gamma))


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

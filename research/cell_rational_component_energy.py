#!/usr/bin/env python3
"""Exact scalar derivative and angular component-form blocks in monic coordinates."""
from fractions import Fraction as F
from functools import lru_cache
import json
import sys
from bernstein_cell_bound import require,rat,load
from cell_rational_low_slot import moment,monic,pair,sparse_claim


SCHEMA="navier_stokes.cell_rational_component_energy.v1"
ONE=(F(1),)


def pmul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return tuple(c)


def shift(p,j):
    return (F(0),)*j+tuple(p)


def derivative(p):
    return tuple(i*p[i] for i in range(1,len(p))) or (F(0),)


def affine_weight(lo,hi):
    # 1-ref(x)^2 = 4(x-lo)(hi-x)/(hi-lo)^2.
    c=F(4)/(hi-lo)**2
    return -c*lo*hi,c*(lo+hi),-c


def inv(a):
    n=len(a)
    b=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        k=next((k for k in range(i,n) if b[k][i]),None)
        require(k is not None,"singular test Gram")
        b[i],b[k]=b[k],b[i]
        v=b[i][i]
        b[i]=[x/v for x in b[i]]
        for k in range(n):
            if k!=i and b[k][i]:
                v=b[k][i]
                b[k]=[x-v*y for x,y in zip(b[k],b[i])]
    return tuple(tuple(row[n:]) for row in b)


def reconstruct(cell,q,s):
    r1,r2,z1,z2=cell
    require(0<=r1<r2 and 0<=z1<z2,"invalid cell")
    require(type(q) is int and 1<=q<=2 and type(s) is int and 0<=s<=2,"degree cap")
    axis=r1==0
    rp,rh=monic(r1,r2,max(q,s),int(axis))
    zp,zh=monic(z1,z2,max(q,s),0)
    low=[(i,j) for i in range(q+1) for j in range(q+1)]
    dim=len(low)+4*(s+1)
    d=[[F(0)]*dim for _ in range(dim)]
    ang=[[F(0)]*dim for _ in range(dim)]
    lw=shift(ONE,int(axis))
    radius=F(1) if axis else r1
    ar,az=affine_weight(r1,r2),affine_weight(z1,z2)
    rr=(-(r1+r2)/(r2-r1),F(2)/(r2-r1))
    rz=(-(z1+z2)/(z2-z1),F(2)/(z2-z1))
    @lru_cache(maxsize=None)
    def integral_r(p):
        return sum((a*moment(r1,r2,j) for j,a in enumerate(p)),F(0))
    @lru_cache(maxsize=None)
    def integral_z(p):
        return sum((a*moment(z1,z2,j) for j,a in enumerate(p)),F(0))
    def inner(a,b,wr,wz):
        return integral_r(pmul(pmul(a[0],b[0]),wr))*integral_z(pmul(pmul(a[1],b[1]),wz))
    def face(e,l):
        return len(low)+e*(s+1)+l
    for a,(i,j) in enumerate(low):
        for b,(m,n) in enumerate(low):
            d[a][b]+=radius*(
                inner((derivative(rp[i]),zp[j]),(derivative(rp[m]),zp[n]),pmul(lw,ar),ONE)
                +inner((rp[i],derivative(zp[j])),(rp[m],derivative(zp[n])),lw,az))
    def projection(out,indices,wr,wz,rowfn):
        if not indices:
            return
        # Monomial test Gram after all explicit weight factors cancel.
        g=[[integral_r(shift(wr,i+k))*integral_z(shift(wz,j+l))
            for k,l in indices] for i,j in indices]
        u=inv(g)
        rows=[rowfn(i,j) for i,j in indices]
        tmp=[[sum((u[a][b]*rows[b][c] for b in range(len(rows))),F(0))
              for c in range(dim)] for a in range(len(rows))]
        for a in range(dim):
            for b in range(a,dim):
                v=sum((rows[k][a]*tmp[k][b] for k in range(len(rows))),F(0))
                out[a][b]+=v
                if a!=b:
                    out[b][a]+=v
    def grid(a,b):
        return [(i,j) for i in range(a) for j in range(b)]
    def lowrow(p,t):
        return [integral_r(pmul(p,rp[i]))*integral_z(pmul(t,zp[j]))
                for i,j in low]+[F(0)]*(4*(s+1))
    def neg(p):
        return tuple(-v for v in p)
    if not axis:
        wi=pmul((-r1,F(1)),ar)
        projection(d,grid(q-1,q+1),wi,ONE,
                   lambda i,j:lowrow(neg(derivative(shift(wi,i))),shift(ONE,j)))
        projection(d,grid(q,q),(-r1,F(1)),az,
                   lambda i,j:lowrow(shift((-r1,F(1)),i),neg(derivative(shift(az,j)))))
    def radial_outer(i,j):
        row=lowrow(neg(derivative(shift(pmul(rr,lw),i+1))),shift(ONE,j))
        for e,r in enumerate((r1,r2)):
            for l in range(s+1):
                row[face(e,l)]+=r**(i+1+int(axis))*integral_z(shift(zp[l],j))
        return row
    projection(d,grid(q,s+1),shift(ONE,1+2*int(axis)),ONE,radial_outer)
    def height_outer(i,j):
        row=lowrow(shift(ONE,i+1),neg(derivative(shift(rz,j))))
        for e,z in enumerate((z1,z2),2):
            for l in range(s+1):
                row[face(e,l)]+=z**j*integral_r(shift(pmul(lw,rp[l]),i))
        return row
    projection(d,grid(s+1,q+1),shift(ONE,1),ONE,height_outer)
    if axis:
        projection(ang,grid(q+1,q+1),shift(ONE,3),ONE,
                   lambda i,j:lowrow(shift(ONE,i+1),shift(ONE,j)))
    else:
        for a,(i,j) in enumerate(low):
            ang[a][a]+=rh[i]*zh[j]/r2
        w=(F(1),-F(1)/r2)
        projection(ang,grid(q,q+1),shift(w,1),ONE,
                   lambda i,j:lowrow(shift(w,i),shift(ONE,j)))
    scales=[rh[i]*zh[j] for i,j in low]+[
        (zh[l] if e<2 else rh[l]) for e in range(4) for l in range(s+1)]
    return d,ang,scales


def sparse(a):
    return [[i,j,str(a[i][j]),"0"] for i in range(len(a))
            for j in range(i,len(a)) if a[i][j]]


def verify(data):
    require(type(data) is dict and set(data)=={
        "schema","cell","degree","side_degree","derivative_form","angular_form"},"invalid fields")
    require(data["schema"]==SCHEMA,"unknown schema")
    cell=data["cell"]
    require(type(cell) is list and len(cell)==4,"invalid cell")
    d,a,h=reconstruct(tuple(map(rat,cell)),data["degree"],data["side_degree"])
    base={"full_certificate_verified":False,"upstream_mapping_verified":False,
          "face_row_mapping_verified":False,"dimension":len(h),
          "coordinate_scale_squared":list(map(str,h))}
    for gate,mat in (("derivative_form",d),("angular_form",a)):
        claim=sparse_claim(data[gate],len(h))
        actual=sparse_claim(sparse(mat),len(h))
        for key in sorted(set(claim)|set(actual)):
            if claim.get(key,(0,0))!=actual.get(key,(0,0)):
                return dict(base,status="FAILED",failed_gate=gate,entry=list(key),
                            computed=list(map(str,actual.get(key,(0,0)))))
    return dict(base,status="CERTIFIED")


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

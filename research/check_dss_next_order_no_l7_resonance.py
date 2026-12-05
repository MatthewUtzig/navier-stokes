#!/usr/bin/env python3
"""Exact-rational degree audit for the next axisymmetric DSS pressure order."""
from fractions import Fraction as F
import random


def add(a,b):
    out=dict(a)
    for k,v in b.items(): out[k]=out.get(k,F(0))+v
    return {k:v for k,v in out.items() if v}

def scale(a,s): return {k:v*s for k,v in a.items() if v*s}

def mul(a,b):
    out={}
    for i,x in a.items():
        for j,y in b.items(): out[i+j]=out.get(i+j,F(0))+x*y
    return {k:v for k,v in out.items() if v}

def deriv(a): return {k-1:k*v for k,v in a.items() if k and k*v}

def h2mul(a): return add(a,scale({k+2:v for k,v in a.items()},F(-1)))

def degree(a): return max(a,default=-1)

def exact_poly(a,n,name):
    if not isinstance(a,dict): raise TypeError(name)
    out={}
    for k,v in a.items():
        if isinstance(k,bool) or not isinstance(k,int) or k<0: raise TypeError(name+' power')
        if isinstance(v,bool) or not isinstance(v,(int,F)): raise TypeError(name+' coefficient')
        if k>n and v: raise ValueError(name+' degree')
        if v: out[k]=F(v)
    return out

def cross_a_e(alpha,sigma,p,q,r):
    c={1:F(1)}
    B=add(add(scale(mul(c,p),-8*alpha),scale(h2mul(deriv(p)),alpha/2)),scale(h2mul(r),-2*sigma))
    H=add(add(scale(mul(c,q),-7*alpha),scale(h2mul(deriv(q)),alpha/2)),scale(mul(c,r),-2*sigma))
    S=add(scale(B,-7),scale(deriv(h2mul(H)),-1))
    return B,H,S

def cross_c_d(f,g,j,p,q,r):
    c={1:F(1)}
    B=add(add(scale(mul(f,p),-8),scale(h2mul(add(mul(g,deriv(p)),mul(q,deriv(f)))),-1)),scale(h2mul(add(mul(g,q),mul(j,r))),-2))
    H=add(add(scale(mul(f,q),-4),scale(mul(p,g),-2)),add(scale(mul(c,mul(g,q)),2),add(scale(h2mul(deriv(mul(g,q))),-1),scale(mul(c,mul(j,r)),-2))))
    S=add(scale(B,-7),scale(deriv(h2mul(H)),-1))
    return B,H,S

def check(alpha,sigma,pe,qe,re,f,g,j,p,q,r):
    pe=exact_poly(pe,5,'E radial'); qe=exact_poly(qe,4,'E polar'); re=exact_poly(re,4,'E azimuthal')
    f=exact_poly(f,2,'C radial'); g=exact_poly(g,1,'C polar'); j=exact_poly(j,1,'C azimuthal')
    p=exact_poly(p,3,'D radial'); q=exact_poly(q,2,'D polar'); r=exact_poly(r,2,'D azimuthal')
    _,_,sa=cross_a_e(F(alpha),F(sigma),pe,qe,re)
    _,_,sc=cross_c_d(f,g,j,p,q,r)
    assert degree(sa)<=6,sa
    assert degree(sc)<=5,sc
    total=add(sa,sc)
    assert degree(total)<=6,total
    assert total.get(7,F(0))==0
    return sa,sc,total

def rp(rng,n): return {k:F(rng.randint(-5,5),rng.randint(1,7)) for k in range(n+1)}

def main():
    rng=random.Random(20261205)
    for _ in range(512):
        check(F(rng.randint(-3,3),rng.randint(1,5)),F(rng.randint(-3,3),rng.randint(1,5)),
              rp(rng,5),rp(rng,4),rp(rng,4),rp(rng,2),rp(rng,1),rp(rng,1),rp(rng,3),rp(rng,2),rp(rng,2))
    print('PASS: 512 exact-rational coefficient samples')
    print('PASS: a-E source degree <= 6; C-D source degree <= 5')
    print('PASS: combined r^-10 pressure source has no l=7 component')
    print('Scope: conditional axisymmetric polynomial-tail expansion only')

if __name__=='__main__': main()

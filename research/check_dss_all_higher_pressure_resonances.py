#!/usr/bin/env python3
"""Exact-rational degree audit for the all-higher axisymmetric resonance rule."""
from fractions import Fraction as F
import random

def add(a,b):
    o=dict(a)
    for k,v in b.items(): o[k]=o.get(k,F(0))+v
    return {k:v for k,v in o.items() if v}
def scale(a,s): return {k:v*s for k,v in a.items() if v*s}
def mul(a,b):
    o={}
    for i,x in a.items():
        for j,y in b.items(): o[i+j]=o.get(i+j,F(0))+x*y
    return {k:v for k,v in o.items() if v}
def deriv(a): return {k-1:k*v for k,v in a.items() if k and k*v}
def h2(a): return add(a,scale({k+2:v for k,v in a.items()},F(-1)))
def deg(a): return max(a,default=-1)
def rp(rng,n): return {k:F(rng.randint(-3,3),rng.randint(1,7)) for k in range(n+1)}
def field(rng,n):
    # W1 has the exceptional radial degree 2; Wn (n>=2) has degree 2n-1.
    tangential = 1 if n == 1 else 2*n-2
    return rp(rng,2 if n==1 else 2*n-1),rp(rng,tangential),rp(rng,tangential)
def cross0(n,alpha,sigma,x):
    f,g,j=x; c={1:F(1)}
    B=add(add(scale(mul(c,f),-(2*n+2)*alpha),scale(h2(deriv(f)),alpha/2)),scale(h2(j),-2*sigma))
    H=add(add(scale(mul(c,g),-(2*n+1)*alpha),scale(h2(deriv(g)),alpha/2)),scale(mul(c,j),-2*sigma))
    return add(scale(B,-(2*n+1)),scale(deriv(h2(H)),-1))
def cross(i,j,x,y):
    fi,gi,ji=x; fj,gj,jj=y; k=i+j
    B=add(add(scale(mul(fi,fj),-(2*k+2)),scale(h2(add(mul(gi,deriv(fj)),mul(gj,deriv(fi)))),-1)),scale(h2(add(mul(gi,gj),mul(ji,jj))),-2))
    c={1:F(1)}
    H=add(add(scale(mul(fi,gj),-2*j),scale(mul(fj,gi),-2*i)),add(scale(mul(c,mul(gi,gj)),2),add(scale(h2(deriv(mul(gi,gj))),-1),scale(mul(c,mul(ji,jj)),-2))))
    return add(scale(B,-(2*k+1)),scale(deriv(h2(H)),-1))
def check():
    rng=random.Random(20261205)
    for n in range(2,9):
        x=field(rng,n)
        s0=cross0(n,F(2,3),F(-4,5),x)
        assert deg(s0)<=2*n,(n,deg(s0))
        total=dict(s0)
        for i in range(1,n):
            j=n-i
            z=cross(i,j,field(rng,i),field(rng,j))
            assert deg(z)<=2*n,(n,i,j,deg(z))
            total=add(total,z)
        assert deg(total)<=2*n
        assert total.get(2*n+1,F(0))==0
    # First order is intentionally exceptional and can reach l=3.
    assert deg(cross0(1,F(1),F(0),field(rng,1)))<=3
    print('PASS: pressure orders n=2..8 and every correction-index split')
    print('PASS: source degree <= 2n, resonant degree 2n+1 absent')
    print('PASS: n=1 retained as the exceptional first-resonance order')
if __name__=='__main__': check()

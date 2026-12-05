#!/usr/bin/env python3
"""Exact-rational audit of the first correction and its l=3 pressure source."""
from fractions import Fraction as F

def add(*ps):
    out={}
    for p in ps:
        for k,v in p.items(): out[k]=out.get(k,F(0))+v
    return {k:v for k,v in out.items() if v}
def scale(p,a): return {k:v*a for k,v in p.items() if v*a}
def mul(p,q):
    out={}
    for i,a in p.items():
        for j,b in q.items(): out[i+j]=out.get(i+j,F(0))+a*b
    return {k:v for k,v in out.items() if v}
def deriv(p): return {k-1:k*v for k,v in p.items() if k and k*v}
def h2mul(p): return add(p,scale({k+2:v for k,v in p.items()},F(-1)))
def coeff(p,k): return p.get(k,F(0))

def source_coeff(alpha,sigma,nu,beta):
    K=F(3,4)*alpha*alpha-sigma*sigma
    A=nu*alpha-beta
    F0={1:alpha}; G0={0:-alpha/F(2)}; J0={0:sigma}
    F1={1:2*A,0:K,2:-3*K}
    G1={0:A,1:-K}
    J1={0:2*nu*sigma,1:-alpha*sigma}
    # B and H for homogeneities -1 and -3.
    B=add(scale(mul(F0,F1),F(-4)),scale(h2mul(add(mul(G0,deriv(F1)),mul(G1,deriv(F0)),scale(mul(G0,G1),F(2)),scale(mul(J0,J1),F(2)))),F(-1)))
    H=add(scale(mul(F0,G1),F(-2)),mul({1:F(2)},mul(G0,G1)),scale(h2mul(deriv(mul(G0,G1))),F(-1)),scale(mul({1:F(2)},mul(J0,J1)),F(-1)))
    S=add(scale(B,F(-3)),scale(deriv(h2mul(H)),F(-1)))
    # Check divergence-free C: F1 + d[(1-c^2)G1]/dc = 0.
    assert add(F1,deriv(h2mul(G1)))=={}
    return coeff(S,3),F1,G1,J1

def check():
    samples=[(F(1),F(1),F(1),F(0)),(F(2),F(1),F(3),F(6)),(F(3),F(2),F(5),F(9))]
    for alpha,sigma,nu,beta in samples:
        c3,_,_,J1=source_coeff(alpha,sigma,nu,beta)
        expected=alpha*(-F(93,4)*alpha*alpha+45*sigma*sigma)
        assert c3==expected,(c3,expected)
        assert J1[0]==2*nu*sigma
    # The resonant coefficient vanishes exactly at sigma^2=31 alpha^2/60.
    assert F(45)*F(31,60)-F(93,4)==0
    # It is independent of beta and nu for fixed alpha,sigma.
    a,s=F(2),F(1)
    c1=source_coeff(a,s,F(1),F(0))[0]
    c2=source_coeff(a,s,F(7),F(13))[0]
    assert c1==c2
    print('PASS: first correction is divergence-free')
    print('PASS: c^3 source coefficient = alpha*(-93 alpha^2/4 + 45 sigma^2)')
    print('PASS: l=3 cancellation requires sigma^2=31 alpha^2/60')
    print('PASS: resonant coefficient independent of viscosity and beta')
    print('PASS: J1 contains the even term 2 nu sigma')
if __name__=='__main__': check()

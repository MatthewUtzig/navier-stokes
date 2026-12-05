#!/usr/bin/env python3
"""Exact-rational rank-3/rank-5 STF angular moments of a x C."""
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
def integ_sphere_axisym(p):
    return sum((F(2)*v/F(k+1) for k,v in p.items() if k%2==0),F(0))
def check_sample(alpha,sigma,nu,beta):
    K=F(3,4)*alpha*alpha-sigma*sigma
    A=nu*alpha-beta
    c={1:F(1)}; c2={2:F(1)}; c3={3:F(1)}
    h2={0:F(1),2:F(-1)}
    F0={1:alpha}; G0={0:-alpha/F(2)}; J0={0:sigma}
    F1={0:K,1:2*A,2:-3*K}; G1={0:A,1:-K}; J1={0:2*nu*sigma,1:-alpha*sigma}
    ur0=F0; ut0=G0; up0=J0
    ur1=F1; ut1=mul(h2,G1); up1=mul(h2,J1)
    # z-components and Euclidean dot product in spherical orthonormal frame.
    uz0=add(mul(ur0,c),scale(mul(ut0,h2),F(-1)))
    uz1=add(mul(ur1,c),scale(mul(G1,h2),F(-1)))
    dot=add(mul(ur0,ur1),mul(ut0,ut1),mul(up0,up1))
    cross_zr=add(mul(uz0,ur1),mul(uz1,ur0))
    # Polarized STF contractions from H3(v)=1/2(5vz^3-3vz|v|^2)
    # and H5(v)=1/8(63vz^5-70vz^3|v|^2+15vz|v|^4).
    k3=add(scale(mul(mul(uz0,uz1),c),F(5)),scale(cross_zr,F(-1)),scale(mul(dot,c),F(-1)))
    k5=add(
        scale(mul(mul(mul(uz0,uz1),c),c2),F(21,2)),
        scale(mul(cross_zr,c2),F(-21,4)),
        scale(mul(dot,c3),F(-7,4)),
        scale(cross_zr,F(3,4)),
        scale(mul(dot,c),F(3,4)),
        scale(mul(mul(ur0,ur1),c),F(3,2)),
    )
    i3=integ_sphere_axisym(k3)
    i5=integ_sphere_axisym(k5)
    expected3=F(2,105)*alpha*(-31*K+14*sigma*sigma)
    expected5=F(2,15)*alpha*K
    assert i3==expected3,(i3,expected3)
    assert i5==expected5,(i5,expected5)
    return i3,i5,K

def check():
    samples=[(F(1),F(1),F(1),F(0)),(F(2),F(1),F(3),F(6)),(F(3),F(2),F(5),F(9))]
    for vals in samples: check_sample(*vals)
    # At the l=3 resonance sigma^2=31 alpha^2/60, the log moment vanishes,
    # while the rank-five a x C power moment is nonzero for alpha != 0.
    alpha=F(60); sigma2=F(31,60)*alpha*alpha
    K=F(3,4)*alpha*alpha-sigma2
    assert K==F(7,30)*alpha*alpha
    i3=F(2,105)*alpha*(-31*K+14*sigma2)
    i5=F(2,15)*alpha*K
    assert i3==0 and i5!=0
    print('PASS: rank-three a x C STF angular moment is proportional to the l=3 resonance')
    print('PASS: l=3 cancellation removes the logarithmic rank-three moment')
    print('PASS: rank-five a x C moment remains nonzero at the l=3 cancellation ratio')
    print('Scope: angular STF contractions only; radial cutoff and full pressure normalization remain separate')
if __name__=='__main__': check()

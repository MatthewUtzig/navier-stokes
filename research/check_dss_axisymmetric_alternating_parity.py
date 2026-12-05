#!/usr/bin/env python3
"""Exact parity audit for axisymmetric pressure-source recursions."""
from fractions import Fraction as F
import random
from check_dss_all_higher_pressure_resonances import add,scale,mul,deriv,h2,deg,cross0,cross,field

def parity(poly):
    ps={k%2 for k,v in poly.items() if v}
    return next(iter(ps)) if len(ps)==1 else (None if not ps else 2)

def random_parity_poly(rng,maxdeg,p):
    powers=list(range(p,maxdeg+1,2))
    return {k:F(rng.choice((-3,-2,-1,1,2,3)),rng.randint(1,5)) for i,k in enumerate(powers) if i==0 or rng.randint(0,1)}

def parity_field(rng,n):
    # F_n parity is n+1 mod 2; G_n,J_n parity n mod 2.
    pf=(n+1)%2; pg=n%2
    maxf=2 if n==1 else 2*n-1
    maxg=1 if n==1 else 2*n-2
    return random_parity_poly(rng,maxf,pf),random_parity_poly(rng,maxg,pg),random_parity_poly(rng,maxg,pg)

def leading_stress_moment_parity(rng):
    # Leading cutoff: u_r odd, scalar G/J even; h*G and h*J are
    # the polar/azimuthal spherical components.
    ur=random_parity_poly(rng,5,1)
    G=random_parity_poly(rng,4,0)
    J=random_parity_poly(rng,4,0)
    uz=add(mul(ur,{1:F(1)}),scale(h2(G),F(-1)))
    u2=add(mul(ur,ur),h2(add(mul(G,G),mul(J,J))))
    c={1:F(1)}; c2={2:F(1)}; c3={3:F(1)}
    k3=add(add(scale(mul(mul(uz,uz),c),F(5,2)),scale(mul(uz,ur),F(-1))),scale(mul(u2,c),F(-1,2)))
    k5=add(add(add(scale(mul(mul(mul(uz,uz),c),c2),F(21,4)),scale(mul(mul(mul(uz,ur),c2),{0:F(1)}),F(-21,4))),scale(mul(u2,c3),F(-7,8))),add(add(scale(mul(uz,ur),F(3,4)),scale(mul(u2,c),F(3,8))),scale(mul(mul(ur,ur),c),F(3,4))))
    assert parity(k3)==1
    assert parity(k5)==1

def check(max_order=10):
    rng=random.Random(20261205)
    leading_stress_moment_parity(rng)
    for n in range(1,max_order+1):
        x=parity_field(rng,n)
        s0=cross0(n,F(2,3),F(-1,4),x)
        assert parity(s0)==n%2,(n,'a-Wn',parity(s0))
        total=dict(s0)
        for i in range(1,n):
            j=n-i
            z=cross(i,j,parity_field(rng,i),parity_field(rng,j))
            assert parity(z)==n%2,(n,i,j,'WiWj',parity(z))
            total=add(total,z)
        assert parity(total)==n%2
    print(f'PASS: source parity alternates through order {max_order}')
    print('PASS: even n pressure source is even; odd n source is odd')
    print('Scope: assumes the alternating coefficient parity class')
if __name__=='__main__': check()

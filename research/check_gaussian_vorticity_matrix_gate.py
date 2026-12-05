#!/usr/bin/env python3
"""Exact-rational algebra regression, not an interval PDE certificate."""
from fractions import Fraction as F

nus = (F(1,100), F(1,7), F(1), F(5,2))
ks = (F(0), F(1,20), F(1,8), F(1,4), F(49,100))
scalar = affine = directional = moving = 0
for nu in nus:
    for k in ks:
        d = F(1,2)-k
        a = d/(2*nu)
        assert 4*nu*a*a-a+2*a*k == 0
        c0 = F(1,4)+3*d/2
        assert c0 == 1-3*k/2
        # Trace-free affine strain + axial rotation. Constant axial vorticity:
        # radial deficit 3*k*z^2, Gaussian E-weighted z^2 = 1/(2*a).
        assert c0+a*3*k/(2*a) == 2*k+(1-2*k)
        # Equality of Gaussian Poincare on a scalar coordinate.
        assert nu == d/(2*a)
        affine += 1
        for mult in (F(1,4),F(1,2),F(1),F(3,2),F(2)):
            q = mult*a
            assert d*d/(4*nu)-(d*q-nu*q*q) == nu*(q-a)**2
            scalar += 1
        ki = (k,k,-2*k)
        di = [F(1,2)-v for v in ki]
        ai = [v/(2*nu) for v in di]
        assert F(1,4)+nu*sum(ai) == 1
        assert all(x/2-2*nu*x*x-x*y == 0 for x,y in zip(ai,ki))
        for x,y in zip(ai,di):
            assert 2*nu*x == y
            assert y/(2*x) == nu
            directional += 1

# Quadratic coefficient of adjoint weight; scalar directional slice.
for nu in (F(1,10),F(1),F(7,3)):
    for a in (F(1,4),F(3,4),F(7,2)):
        for ap in (F(-3,2),F(0),F(7,5)):
            for b in (F(-2,3),F(0),F(4,5)):
                direct = -ap+4*nu*a*a-a-2*a*b
                delta = a*b+a/2-2*nu*a*a+ap/2
                assert direct == -2*delta
                moving += 1

assert (scalar,affine,directional,moving) == (100,20,60,81)
print(f"PASS scalar={scalar}, affine={affine}, directional={directional}, moving={moving}")

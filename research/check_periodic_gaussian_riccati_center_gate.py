#!/usr/bin/env python3
"""Exact-rational checks of Riccati width / center defect algebra."""
from fractions import Fraction as F

cnt_r = cnt_c = cnt_o = cnt_b = 0
for nu in (F(1,100),F(1,7),F(1),F(5,2)):
    for astar in (F(1,5), F(2), F(9,4)):
        for deriv in (F(-3,2),F(0),F(7,5)):
            d=2*nu*astar-deriv/(2*astar)
            assert deriv==4*nu*astar**2-2*d*astar
            for theta in (F(1,5),F(1,2),F(4,5)):
                a=theta*astar
                q=theta*deriv/2+a*d-2*nu*a*a
                assert q==2*nu*theta*(1-theta)*astar**2 and q>0
                cnt_r+=1
                for h in (F(-3,2), F(0), F(7,3)):
                    penalty=theta*h*h/(8*nu*(1-theta))
                    assert penalty==a*a*h*h/(4*q)
                    for r in (F(-2),F(0),F(5,3),-a*h/(2*q)):
                        assert q*r*r+a*h*r+penalty == q*(r+a*h/(2*q))**2
                        cnt_c+=1
for K in (F(1,7), F(1), F(9,2)):
    for z in (F(1,10), F(1,2), F(9,10)):
        L=K*z*z
        for theta in (F(1,100), F(1,5), F(3,5), F(99,100), 1-z):
            x=1-theta
            f=K*theta-L*theta/(1-theta)
            assert K*(1-z)**2-f==K*(x-z)**2/x
            cnt_o+=1
    for mult in (F(1), F(2), F(3)):
        L=K*mult
        for theta in (F(1,100),F(1,5),F(3,5),F(99,100)):
            assert K*theta-L*theta/(1-theta)<=0
            cnt_b+=1
assert (cnt_r,cnt_c,cnt_o,cnt_b)==(108,1296,45,36)
print(f"PASS riccati={cnt_r}, square={cnt_c}, optimizer={cnt_o}, boundary={cnt_b}")

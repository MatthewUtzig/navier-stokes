#!/usr/bin/env python3
"""Exact scaling bookkeeping; not a PDE solver or profile construction."""
from fractions import Fraction as F
volume, pulse = F(-3), F(-2)
W6 = 6*F(1,2) + volume
G2 = 2*F(3,2) + volume
Omega2 = 2*F(3,2) + volume
H2_spacetime = 2*F(5,2) + volume + pulse
second = 4*F(3,2) + volume + pulse
assert (W6,G2,Omega2,H2_spacetime)==(0,0,0,0)
assert second == 1
print("PASS: W L6, G L2, Omega L2, spacetime H L2 are scale-bounded")
print("PASS: spacetime integral |G|^2 |Omega|^2 scales as L")
print("LIMIT: diagnostic family is not asserted to solve the profile PDE")

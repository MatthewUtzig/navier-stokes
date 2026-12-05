#!/usr/bin/env python3
"""Exact Holder bookkeeping regression; exponent arithmetic only."""
from fractions import Fraction as F

def check(name, time_reciprocals, space_reciprocals):
    t=sum(time_reciprocals, F(0)); x=sum(space_reciprocals, F(0))
    assert t <= 1, (name, "time", t)
    assert x == 1, (name, "space", x)
    print(f"PASS {name}: time={t}, space={x}")

check("stretching", [F(1,4)]*3, [F(1,3)]*3)
check("transport", [F(0),F(1,4),F(1,2)],
      [F(1,6),F(1,3),F(1,2)])
check("cutoff transport", [F(0),F(1,8),F(1,8)],
      [F(1,6),F(5,12),F(5,12)])
check("diffusion cutoff", [F(1,2),F(0)],
      [F(1,2),F(1,2)])
check("drift cutoff", [F(0),F(0)],
      [F(1,2),F(1,2)])
assert F(1)-F(3,4)==F(1,4)
print("PASS 3D drift coefficient 1/4")

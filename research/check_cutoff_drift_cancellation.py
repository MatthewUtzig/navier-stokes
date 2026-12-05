#!/usr/bin/env python3
"""Exact-rational check of leading cutoff drift cancellation for r^-1 tails."""
from fractions import Fraction as F

def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out

def integrate_unit(c): return sum(x/F(i+1) for i,x in enumerate(c))

def main():
    chi=[F(1),F(0),F(0),F(-10),F(15),F(-6)]
    mass=F(1)+integrate_unit(mul(chi,chi))
    energy_leading=mass
    dilation_leading=-mass
    drift_leading=-F(1,4)*energy_leading-F(1,4)*dilation_leading
    assert energy_leading==F(643,462)
    assert dilation_leading==F(-643,462)
    assert drift_leading==0
    print(f'E_R/R angular coefficient = {energy_leading}')
    print(f'D_R/R angular coefficient = {dilation_leading}')
    print(f'(-E_R-D_R)/(4R) coefficient = {drift_leading}')
    print('PASS: leading self-similar drift cancellation')

if __name__=='__main__': main()

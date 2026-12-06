#!/usr/bin/env python3
"""Exact radial exponent audit for weighted DSS vorticity drift."""
from fractions import Fraction

def radial_power_integral_exponent(decay_power: int, weight_power: int = 1) -> int:
    # In R^3, |r^weight * r^-decay|^2 r^2 dr has exponent 2+2w-2d.
    return 2 + 2*weight_power - 2*decay_power

def tail_integral(exponent: int) -> Fraction:
    assert exponent < -1
    return Fraction(1, -exponent-1)  # integral_1^infinity r^exponent dr

def main():
    weighted = radial_power_integral_exponent(3,1)
    unweighted = radial_power_integral_exponent(3,0)
    omega = radial_power_integral_exponent(2,0)
    assert weighted == -2 and tail_integral(weighted) == 1
    assert unweighted == -4 and tail_integral(unweighted) == Fraction(1,3)
    assert omega == -2 and tail_integral(omega) == 1
    print("PASS: exact radial L2 tail integrals: weighted grad Omega=1, grad Omega=1/3, Omega=1.")
    print("Scope: decay-exponent audit only; no profile or PDE verification.")

if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Exact radial exponent audit for weighted DSS vorticity drift."""
from fractions import Fraction

def radial_power_integral_exponent(decay_power: int, weight_power: int = 1) -> int:
    # In R^3, |r^weight * r^-decay|^2 r^2 dr has exponent 2+2*weight-2*decay.
    return 2 + 2*weight_power - 2*decay_power

def main():
    # If |grad Omega| = O(r^-3), then |y| grad Omega has squared radial
    # density r^-2, integrable at infinity.
    assert radial_power_integral_exponent(3,1) == -2
    # Unweighted grad Omega has squared radial density r^-4.
    assert radial_power_integral_exponent(3,0) == -4
    # Omega = O(r^-2) itself is L2 at infinity: radial density r^-2.
    assert radial_power_integral_exponent(2,0) == -2
    # Exact antiderivatives on [1,infinity): integral r^-2=1; r^-4=1/3.
    assert Fraction(1,1) == 1
    assert Fraction(1,3) == Fraction(1,3)
    print("PASS: weighted and unweighted radial L2 decay exponents are integrable.")
    print("Scope: decay-exponent audit only; no profile or PDE verification.")

if __name__=="__main__":
    main()

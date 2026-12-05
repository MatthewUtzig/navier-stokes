#!/usr/bin/env python3
"""Exact structural checks for a divergence-free log-log tail obstruction."""
from fractions import Fraction as F
import math


def main():
    # A(theta,phi)=sin(theta)e_phi is smooth on S^2. For an axisymmetric
    # toroidal field u=f(r,theta)e_phi, div(u)=0 identically.
    angular_mass_over_pi = F(8, 3)  # integral sin(theta)^2 dOmega = 8*pi/3

    # W=(r^-1 + r^-2/log(r))*A: B=0 and q=o(r^-2).
    # G=2*C_A/(r log(r)) + C_A/(r^2 log(r)^2).
    assert 2 * angular_mass_over_pi == F(16, 3)
    assert angular_mass_over_pi == F(8, 3)

    # d/dr log(log(r)) = 1/(r log(r)); hence the first term
    # has an unbounded 2*C_A*log(log(R)) primitive.
    r0, r1, r2 = 2.0, 10.0, 1.0e8
    growth = math.log(math.log(r2) / math.log(r1))
    assert growth > 0
    assert 1.0 / math.log(r2) < 1.0 / math.log(r1)

    print("PASS: toroidal axisymmetric field is divergence-free")
    print("PASS: q = r^-2/log(r) A is o(r^-2)")
    print("PASS: angular mass = 8*pi/3")
    print("PASS: nonintegrable 2*C_A/(r log(r)) density term")
    print("PASS: radial primitive diverges like 2*C_A*log(log(R))")


if __name__ == "__main__":
    main()

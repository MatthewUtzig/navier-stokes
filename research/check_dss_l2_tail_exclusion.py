#!/usr/bin/env python3
"""Exact-rational checks for the periodic ball-energy ODE bound.

This checks the scalar ODE algebra used in DSS_L2_TAIL_EXCLUSION_VIA_ESS.
It does not verify a Navier-Stokes profile or the ESS theorem.
"""
from fractions import Fraction as Q


def periodic_bound(a, period, c_sigma, h, radius):
    assert a > 1 and period > 0 and radius >= 1
    sigma_integral = c_sigma / radius**2
    bound = a / (a - 1) * (
        radius * sigma_integral / 2 + period * h
    )
    uniform_cap = a / (a - 1) * (c_sigma / 2 + period * h)
    assert bound <= uniform_cap
    return bound, uniform_cap


def check_constant_forcing_solution():
    # For m' = m/2 - R*sigma/2 + h, the constant periodic
    # solution is m = R*sigma - 2*h.
    for a in (Q(3, 2), Q(2), Q(3)):
        radius, sigma, h = Q(4), Q(1, 8), Q(1, 4)
        mass = radius * sigma - 2 * h
        assert mass / 2 - radius * sigma / 2 + h == 0


def main():
    for a in (Q(3, 2), Q(2), Q(3)):
        for period in (Q(1, 2), Q(1), Q(2)):
            for radius in (Q(1), Q(2), Q(5), Q(10)):
                periodic_bound(a, period, Q(3), Q(2, 3), radius)
    check_constant_forcing_solution()
    print("PASS: exact-rational periodic ODE and uniform tail-mass bound checks")


if __name__ == "__main__":
    main()

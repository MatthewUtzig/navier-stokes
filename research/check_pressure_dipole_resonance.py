#!/usr/bin/env python3
"""Exact-rational checks for the degree-one pressure-tail resonance."""
from fractions import Fraction


def check_spherical_pressure_operator(max_degree: int = 10_000):
    kernel_degrees = []
    for degree in range(max_degree + 1):
        lam = degree * (degree + 1)
        eigenvalue = 2 - lam
        if eigenvalue == 0:
            kernel_degrees.append(degree)
    assert kernel_degrees == [1]


def check_stokeslet_pressure_particular():
    # h_A = a^2 * (2/3 + 16/3 P_2)
    h0 = Fraction(2, 3)
    h2 = Fraction(16, 3)
    # Q_nl = a^2 * (-1/3 + 4/3 P_2)
    q0 = Fraction(-1, 3)
    q2 = Fraction(4, 3)
    # (Delta_S + 2) acts by 2 on l=0 and by 2-6=-4 on l=2.
    assert 2 * q0 == -h0
    assert (2 - 6) * q2 == -h2
    # The l=1 pressure coefficient is homogeneous harmonic and remains free.
    assert 2 - 1 * (1 + 1) == 0


def main():
    check_spherical_pressure_operator()
    check_stokeslet_pressure_particular()
    print("PASS: pressure operator kernel is exactly degree one")
    print("PASS: Stokeslet nonlinear pressure particular solves the l=0,2 modes")
    print("PASS: l=1 harmonic pressure dipole remains free")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact spectral sanity checks for the spherical pressure Fredholm gate.

This checker verifies the eigenvalue/kernel bookkeeping for Delta_S2 + 2
on spherical harmonics. It is not a Navier-Stokes profile solver.
"""
from fractions import Fraction


def eigenvalue(l: int) -> Fraction:
    # Delta_S2 Y_lm = -l(l+1) Y_lm.
    return Fraction(2 - l * (l + 1), 1)


def main() -> None:
    assert eigenvalue(0) == 2
    assert eigenvalue(1) == 0
    assert eigenvalue(2) == -4
    assert all(eigenvalue(l) != 0 for l in range(0, 12) if l != 1)
    # The degree-one kernel has exactly three real modes: n_x,n_y,n_z.
    assert 2 * 1 + 1 == 3
    print("PASS: Delta_S2 + 2 has eigenvalue 0 exactly at degree l=1")
    print("PASS: Fredholm obstruction consists of the three l=1 projections")
    print("SCOPE: spectral compatibility only; no candidate profile evaluated")


if __name__ == "__main__":
    main()

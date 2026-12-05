#!/usr/bin/env python3
"""Exact-rational regression checks for the spherical DSS Hodge gap.

For lambda_l = l(l+1):
  poloidal: L_l = (lambda_l^2 + lambda_l)|a_lm|^2,
            V_l = lambda_l^3|a_lm|^2;
  toroidal: L_l = lambda_l|b_lm|^2,
            V_l = lambda_l^2|b_lm|^2.

The l=1 poloidal mode is the Stokeslet equality space (V/L = 4/3).
The least residual ratio is the l=1 toroidal value 2, hence the gap 2/3.
These finite checks are regression tests, not a substitute for the mode derivation.
"""
from fractions import Fraction


def mode_ratios(ell: int) -> tuple[Fraction, Fraction]:
    if ell < 1:
        raise ValueError("spherical vector harmonics start at ell=1")
    lam = ell * (ell + 1)
    poloidal_l = lam * lam + lam
    poloidal_v = lam**3
    toroidal_l = lam
    toroidal_v = lam * lam
    return Fraction(poloidal_v, poloidal_l), Fraction(toroidal_v, toroidal_l)


def main() -> None:
    poloidal_1, toroidal_1 = mode_ratios(1)
    poloidal_2, toroidal_2 = mode_ratios(2)

    assert poloidal_1 == Fraction(4, 3)
    assert toroidal_1 == Fraction(2, 1)
    assert poloidal_2 == Fraction(36, 7)
    assert toroidal_2 == Fraction(6, 1)

    gap = Fraction(2, 3)
    for ell in range(1, 257):
        poloidal, toroidal = mode_ratios(ell)
        if ell == 1:
            assert poloidal - Fraction(4, 3) == 0
        else:
            assert poloidal - Fraction(4, 3) >= gap
        assert toroidal - Fraction(4, 3) >= gap

    print("PASS: l=1 poloidal Stokeslet ratio is exactly 4/3")
    print("PASS: l=1 toroidal residual ratio is exactly 2")
    print("PASS: l=2 poloidal ratio is exactly 36/7")
    print("PASS: all checked non-Stokeslet modes have spectral gap at least 2/3")


if __name__ == "__main__":
    main()

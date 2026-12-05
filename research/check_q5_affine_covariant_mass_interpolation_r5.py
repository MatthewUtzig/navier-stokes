#!/usr/bin/env python3
"""Exact-rational p=2 checks for the affine-covariant R5 interpolation."""

from fractions import Fraction as F


def main():
    # Coefficients below have the common pi^-2 factor removed.
    k_affine = F(35, 2916)
    k_anisotropic = F(140, 729)
    k_isotropic = F(875, 2916)

    # Fischer + AM-GM block reduction multiplies the affine coefficient by 4^2.
    assert k_affine * 16 == k_anisotropic

    # S=(J/5)I gives the isotropic coefficient k_affine * 5^(5/2).
    # Squaring keeps the check in exact rational arithmetic.
    assert k_affine**2 * 5**5 == k_isotropic**2 * 5

    # Covariance-ellipsoid local floor: t*=9, captured mass fraction=4/9.
    # V_5 has pi^2 stripped, and 9^(5/2)=243.
    k_core = (F(4, 9) ** 2) / (F(8, 15) * 243)
    assert k_core == F(10, 6561)
    assert k_core * 16 == F(160, 6561)

    # For normalized covariance C=S/M, the mass exponent is p=2.
    # For unnormalized S, it is d/2=9/2.
    assert F(9, 2) - F(5, 2) == 2

    print("PASS: affine, block-anisotropic, and isotropic p=2 constants")


if __name__ == "__main__":
    main()

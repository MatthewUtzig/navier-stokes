#!/usr/bin/env python3
"""Exact-rational checks for Lp fractional DSS dilation-duality coefficients.

This validates coefficient and scaling algebra only. It does not prove the
fractional Fourier commutator, Lp integration by parts, or a PDE profile.
"""

from fractions import Fraction as F


def critical_order(dimension: int, p: F) -> F:
    if type(dimension) is not int or dimension < 2:
        raise ValueError("dimension must be an integer >= 2")
    if not isinstance(p, F) or p <= 1:
        raise ValueError("p must be an exact Fraction greater than one")
    return F(dimension, 1) / p - 1


def duality_shift(dimension: int, p: F, sigma: F) -> F:
    if not isinstance(p, F) or not isinstance(sigma, F):
        raise TypeError("p and sigma must be exact Fractions")
    return (sigma + 1 - F(dimension, 1) / p) / 2


def profile_and_residual_scales(dimension: int, p: F, sigma: F) -> tuple[F, F]:
    profile = F(dimension, 1) / p - 1 - sigma
    residual = F(dimension, 1) / p - 3 - sigma
    return profile, residual


def check_critical_index_and_shift() -> None:
    p_values = (F(3, 2), F(2), F(5, 2), F(3), F(4), F(6), F(8))
    offsets = (
        F(-1), F(-1, 2), F(-1, 4), F(0),
        F(1, 4), F(1, 2), F(1), F(3, 2), F(3),
    )
    for dimension in range(2, 9):
        for p in p_values:
            critical = critical_order(dimension, p)
            assert duality_shift(dimension, p, critical) == 0
            for offset in offsets:
                sigma = critical + offset
                shift = duality_shift(dimension, p, sigma)
                assert shift == offset / 2
                if offset > 0:
                    assert shift > 0
                elif offset < 0:
                    assert shift < 0
                else:
                    assert shift == 0


def check_three_dimensional_critical_endpoints() -> None:
    # The scale-critical L^3 and homogeneous H^(1/2) endpoints.
    assert critical_order(3, F(3)) == 0
    assert duality_shift(3, F(3), F(0)) == 0
    assert critical_order(3, F(2)) == F(1, 2)
    assert duality_shift(3, F(2), F(1, 2)) == 0

    # Nearby noncritical examples.
    assert duality_shift(3, F(3), F(1)) == F(1, 2)
    assert duality_shift(3, F(2), F(1)) == F(1, 4)
    assert duality_shift(3, F(3), F(1, 2)) == F(1, 4)


def check_low_frequency_scaling() -> None:
    # W_L=L^-1 phi(y/L): the profile norm is L^(d/p-1-sigma);
    # diffusion and quadratic terms are both lower by exactly L^-2.
    p_values = (F(3, 2), F(2), F(3), F(4), F(6))
    for dimension in range(2, 9):
        for p in p_values:
            critical = critical_order(dimension, p)
            for offset in (F(1, 4), F(1, 2), F(1), F(3, 2), F(3)):
                sigma = critical + offset
                profile, residual = profile_and_residual_scales(
                    dimension, p, sigma
                )
                assert profile - residual == 2
                assert duality_shift(dimension, p, sigma) == offset / 2


def main() -> None:
    check_critical_index_and_shift()
    check_three_dimensional_critical_endpoints()
    check_low_frequency_scaling()
    print(
        "PASS: Lp critical indices, exact duality shifts, 3D L3/H1/2 "
        "endpoints, and L^-2 scaling in dimensions 2..8"
    )


if __name__ == "__main__":
    main()

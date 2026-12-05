#!/usr/bin/env python3
"""Exact-rational checks for fractional DSS dilation-coercivity coefficients.

This checks coefficient identities and scaling exponents only. It does not
prove the Fourier commutator, operator-domain assumptions, or a PDE profile.
"""

from fractions import Fraction as F


def critical_index(dimension: int) -> F:
    if type(dimension) is not int or dimension < 2:
        raise ValueError("spatial dimension must be an integer >= 2")
    return F(dimension, 2) - 1


def dilation_shift(dimension: int, sigma: F) -> F:
    if not isinstance(sigma, F):
        raise TypeError("sigma must be supplied as an exact Fraction")
    return (2 * sigma + 2 - dimension) / 4


def profile_and_residual_scales(dimension: int, sigma: F) -> tuple[F, F]:
    profile = F(dimension, 2) - 1 - sigma
    residual = F(dimension, 2) - 3 - sigma
    return profile, residual


def check_critical_shift() -> None:
    for dimension in range(2, 9):
        critical = critical_index(dimension)
        assert dilation_shift(dimension, critical) == 0
        for numerator in range(-8, 33):
            sigma = F(numerator, 4)
            shift = dilation_shift(dimension, sigma)
            assert shift == (sigma - critical) / 2
            assert shift * shift == (sigma - critical) ** 2 / 4
            if sigma > critical:
                assert shift > 0
            elif sigma < critical:
                assert shift < 0
            else:
                assert shift == 0


def check_three_dimensional_integer_orders() -> None:
    assert critical_index(3) == F(1, 2)
    assert dilation_shift(3, F(1, 2)) == 0
    assert dilation_shift(3, F(1)) == F(1, 4)
    assert dilation_shift(3, F(2)) == F(3, 4)
    for order in range(1, 17):
        assert dilation_shift(3, F(order)) == F(2 * order - 1, 4)


def check_tail_family_scaling() -> None:
    # W_L=L^{-1} phi(y/L): the profile norm scales as
    # L^(d/2-1-sigma); both Delta and quadratic terms scale two
    # powers of L lower.
    for dimension in range(2, 9):
        critical = critical_index(dimension)
        for offset in (F(1, 4), F(1, 2), F(3, 2), F(3)):
            sigma = critical + offset
            profile, residual = profile_and_residual_scales(dimension, sigma)
            assert profile - residual == 2
            assert dilation_shift(dimension, sigma) == offset / 2

    for sigma in (F(3, 4), F(1), F(3, 2), F(2), F(5, 2)):
        profile, residual = profile_and_residual_scales(3, sigma)
        assert profile == F(1, 2) - sigma
        assert residual == -F(3, 2) - sigma
        assert profile - residual == 2


def main() -> None:
    check_critical_shift()
    check_three_dimensional_integer_orders()
    check_tail_family_scaling()
    print(
        "PASS: fractional DSS shift, critical index, integer special cases, "
        "and L^-2 low-frequency scaling in dimensions 2..8"
    )


if __name__ == "__main__":
    main()
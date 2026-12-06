#!/usr/bin/env python3
"""Exact-rational audit of the backward-DSS radial flux signs."""

from fractions import Fraction as Q


def check_integrated_identity() -> None:
    radius = Q(7, 3)
    energy = Q(37, 5)
    nu = Q(3, 7)
    enstrophy = Q(11, 13)
    nonlinear_flux = Q(2, 9)
    pressure_flux = Q(1, 17)
    viscous_boundary = Q(5, 19)

    remainder = (
        2 * nonlinear_flux
        + 4 * pressure_flux
        - 4 * nu * viscous_boundary
    )
    slope = (energy - 4 * nu * enstrophy - remainder) / radius

    drift = radius * slope / 4 - energy / 4
    convection = nonlinear_flux / 2
    pressure = pressure_flux
    viscous_after_moving_rhs_left = (
        -nu * viscous_boundary + nu * enstrophy
    )
    assert (
        drift + convection + pressure + viscous_after_moving_rhs_left
        == 0
    )
    assert energy - 4 * nu * enstrophy == radius * slope + remainder
    assert energy + 4 * nu * enstrophy != radius * slope + remainder


def check_derivative_and_finite_part_signs() -> None:
    radius = Q(19, 4)
    slope = Q(7, 5)
    nu = Q(3, 2)
    enstrophy = Q(5, 3)
    remainder = Q(1, 11)
    energy = radius * slope + 4 * nu * enstrophy + remainder

    direct = (radius * slope - energy) / radius**2
    corrected = (-4 * nu * enstrophy - remainder) / radius**2
    wrong_sign = (4 * nu * enstrophy - remainder) / radius**2
    assert direct == corrected
    assert direct != wrong_sign

    g_infinity = Q(5, 3)
    g_tail = Q(1, 7)
    e_finite = Q(2, 9)
    e = slope * radius + 4 * nu * g_infinity + e_finite
    g = g_infinity - g_tail
    rem = Q(1, 11)
    direct_slope_defect = (
        e - slope * radius - 4 * nu * g - rem
    ) / radius
    split_slope_defect = (
        e - slope * radius - 4 * nu * g_infinity
        - 4 * nu * (g - g_infinity) - rem
    ) / radius
    wrong_finite_part = (
        e - slope * radius + 4 * nu * g_infinity
        - 4 * nu * (g - g_infinity) - rem
    ) / radius
    assert direct_slope_defect == split_slope_defect
    assert direct_slope_defect != wrong_finite_part


def check_enstrophy_tail_sign() -> None:
    nu = Q(3, 7)
    g_star = Q(2, 5)
    g = g_star
    # Worst permitted negative remainder: |Rem| = 2 nu g_star.
    rem = -2 * nu * g_star
    numerator = -4 * nu * g - rem
    assert numerator == -2 * nu * g_star
    assert numerator <= -2 * nu * g_star


def check_zero_trace_scalar_countermodel() -> None:
    nu = Q(3, 2)
    g_star = Q(5, 3)
    lam = Q(0)
    for radius in (Q(2), Q(3), Q(10), Q(100)):
        enstrophy = g_star
        remainder = Q(0)
        energy = 4 * nu * g_star + lam * radius
        slope = lam
        assert energy - 4 * nu * enstrophy == radius * slope + remainder
        trace_ratio = energy / radius
        assert trace_ratio == lam + 4 * nu * g_star / radius
        assert trace_ratio > lam
    # The scalar identity admits Lambda=0; it cannot force Lambda>0.
    assert lam == 0


def main() -> None:
    check_integrated_identity()
    check_derivative_and_finite_part_signs()
    check_enstrophy_tail_sign()
    check_zero_trace_scalar_countermodel()
    print("PASS: 4 exact-rational DSS radial-flux sign/countermodel checks")


if __name__ == "__main__":
    main()

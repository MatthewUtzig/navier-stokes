#!/usr/bin/env python3
"""Exact stress-Hessian evaluation of the first D19 pressure resonance."""
from fractions import Fraction

from check_dss_d19_first_allowed_vector_pressure_coupling import (
    IMAG, ONE, beta_even_moment, e_add, e_canonical, e_c_over_s,
    e_dtheta, e_div_s, e_mul, e_scale, g, g_scale,
)


def vector_components(ell, m, radial_power, harmonic):
    tangential = Fraction(2 - radial_power, ell * (ell + 1))
    return [
        harmonic,
        e_scale(e_dtheta(harmonic), tangential),
        e_scale(e_div_s(e_scale(harmonic, g_scale(IMAG, m))), tangential),
    ]


def solid_harmonic_hessian(degree, m, harmonic):
    """Hessian in the orthonormal spherical frame at r=1."""
    dtheta = e_dtheta(harmonic)
    dtheta2 = e_dtheta(dtheta)
    dphi = e_scale(harmonic, g_scale(IMAG, m))
    dphi2 = e_scale(harmonic, -m * m)
    dtheta_phi = e_scale(dtheta, g_scale(IMAG, m))

    rr = e_scale(harmonic, degree * (degree - 1))
    rtheta = e_scale(dtheta, degree - 1)
    rphi = e_scale(e_div_s(dphi), degree - 1)
    thetatheta = e_add(e_scale(harmonic, degree), dtheta2)
    thetaphi = e_add(
        e_div_s(dtheta_phi),
        e_scale(e_c_over_s(e_div_s(dphi)), -1),
    )
    phiphi = e_add(
        e_add(e_scale(harmonic, degree), e_c_over_s(dtheta)),
        e_div_s(e_div_s(dphi2)),
    )
    return [
        [rr, rtheta, rphi],
        [rtheta, thetatheta, thetaphi],
        [rphi, thetaphi, phiphi],
    ]


def integrate_even_expression(q_power, polynomial):
    assert q_power >= 0 and q_power % 2 == 0
    radial_power = q_power // 2
    total = Fraction(0)
    for power, coefficient in polynomial.items():
        assert power % 2 == 0
        assert coefficient[1] == 0
        total += coefficient[0] * beta_even_moment(power // 2, radial_power)
    return total


def main():
    degree = 39
    y1 = {19: {0: ONE}}       # sin(theta)^19 exp(i 19 phi)
    y2 = {19: {1: ONE}}       # cos(theta) sin(theta)^19 exp(i 19 phi)
    y_target_bar = {38: {1: ONE}}  # cos(theta) sin(theta)^38 exp(-i 38 phi)

    u1 = vector_components(19, 19, 19, y1)
    u2 = vector_components(20, 19, 21, y2)
    hessian = solid_harmonic_hessian(degree, -38, y_target_bar)

    # z(x-iy)^38 is harmonic: the Hessian trace must vanish exactly.
    hessian_trace = e_add(e_add(hessian[0][0], hessian[1][1]), hessian[2][2])
    _, hessian_trace_polynomial = e_canonical(hessian_trace)
    assert not hessian_trace_polynomial

    # T_ij = U1_j U2_i + U2_j U1_i.
    stress = [
        [
            e_add(e_mul(u1[j], u2[i]), e_mul(u2[j], u1[i]))
            for j in range(3)
        ]
        for i in range(3)
    ]
    contraction = {}
    for i in range(3):
        for j in range(3):
            contraction = e_add(
                contraction,
                e_mul(stress[i][j], hessian[i][j]),
            )

    q_power, polynomial = e_canonical(contraction)
    expected_polynomial = {
        0: g(Fraction(-361, 700)),
        2: g(Fraction(69844, 525)),
        4: g(Fraction(-707807, 300)),
        6: g(Fraction(73112, 7)),
    }
    assert q_power == 72
    assert polynomial == expected_polynomial

    J = integrate_even_expression(q_power, polynomial)
    target_norm = beta_even_moment(1, 38)
    coefficient = J / target_norm
    assert J == Fraction(
        60474625179628676606590976,
        550302524703764553262917375,
    )
    assert coefficient == Fraction(6403, 210)
    pressure_log_coefficient = coefficient / (2 * degree + 1)
    assert pressure_log_coefficient == Fraction(6403, 16590)

    print("PASS: exact trace-free Hessian of z(x-iy)^38")
    print("PASS: exact stress-Hessian polynomial for the (9,10) mode pair")
    print(f"PASS: stress projection J={J}")
    print(f"PASS: recovered pressure-source coefficient C={coefficient}")
    print(f"PASS: resonant pressure-log coefficient C/79={pressure_log_coefficient}")


if __name__ == "__main__":
    main()

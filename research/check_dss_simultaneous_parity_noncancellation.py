#!/usr/bin/env python3
"""Exact polynomial parity check for a simultaneous all-order DSS tail.

Imports the exact-rational radial polynomial engine from the all-order
U x V_k calculation. No floating-point arithmetic is used.
"""
from fractions import Fraction as Q

import check_dss_all_order_pressure_resonance as base


def build_v(k):
    h = base.real_zeta_power(2 * k)
    g = {e + (4 * k,): c for e, c in h.items()}
    grad = [base.rdiff(g, axis) for axis in range(3)]
    # V_k = e_2 x grad(g_k) = (g_z, 0, -g_x).
    return [grad[2], {}, base.rscale(grad[0], -1)]


def build_u():
    return [
        {(1, 0, 1, 3): Q(1)},
        {(0, 1, 1, 3): Q(1)},
        {(0, 0, 0, 1): Q(1), (0, 0, 2, 3): Q(1)},
    ]


def main():
    U = build_u()
    assert base.homogeneous_degrees(U) == {-1}

    # U is inversion-even; every V_k is inversion-odd.
    # A second derivative preserves inversion parity.
    for k in range(1, 9):
        Vk = build_v(k)
        assert base.homogeneous_degrees(Vk) == {-1 - 2 * k}
        assert base.normalize_to_M(base.divergence(Vk), 4 * k + 4) == {}

        # The complete U x V_k cross source has the already verified odd
        # resonant coefficient -8 k^2 in azimuthal mode 2k+1.
        source_uv = base.double_divergence_cross(U, Vk)
        poly_uv = base.normalize_to_M(source_uv, 4 * k + 7)
        ell = 2 * k + 1
        A, B = base.highest_mode_coefficients(poly_uv, ell)
        assert A == B == Q(-8 * k * k)

        # Every V_i x V_j source with i+j=k is inversion-even.
        # Its common-denominator numerator therefore has even total degree,
        # whereas the resonant harmonic Y_{2k+1} has odd parity.
        for i in range(1, k):
            j = k - i
            Vi, Vj = build_v(i), build_v(j)
            source_vv = base.double_divergence_cross(Vi, Vj)
            assert base.homogeneous_degrees([source_vv]) == {-4 - 2 * k}
            poly_vv = base.normalize_to_M(source_vv, 4 * k + 8)
            expected_degree = 2 * k + 4
            assert all(sum(exponents) == expected_degree for exponents in poly_vv)
            assert all(sum(exponents) % 2 == 0 for exponents in poly_vv)

    print("PASS: U is even and every V_k is odd for k=1..8")
    print("PASS: every V_i x V_j source with i+j=k is even for k=2..8")
    print("PASS: V_i x V_j cannot cancel the odd L=2k+1 pressure resonance")
    print("PASS: the simultaneous-tail resonant coefficient remains -8*k^2*a_k")
    print("Scope: algebraic homogeneous tail only; not a Navier-Stokes profile or blow-up proof.")


if __name__ == "__main__":
    main()

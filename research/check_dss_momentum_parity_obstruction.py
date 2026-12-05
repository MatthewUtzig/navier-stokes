#!/usr/bin/env python3
"""Exact-rational momentum-parity obstruction for the prescribed U + sum a_k V_k tail."""
from fractions import Fraction as Q

import check_dss_all_order_pressure_resonance as base


def build_u():
    return [
        {(1, 0, 1, 3): Q(1)},
        {(0, 1, 1, 3): Q(1)},
        {(0, 0, 0, 1): Q(1), (0, 0, 2, 3): Q(1)},
    ]


def build_v(k):
    h = base.real_zeta_power(2 * k)
    g = {e + (4 * k,): c for e, c in h.items()}
    grad = [base.rdiff(g, axis) for axis in range(3)]
    # V_k = e_2 x grad(g_k) = (g_z, 0, -g_x).
    return [grad[2], {}, base.rscale(grad[0], -1)]


def directional(a, v):
    out = []
    for component in v:
        value = {}
        for axis in range(3):
            value = base.radd(value, base.rmul(a[axis], base.rdiff(component, axis)))
        out.append(value)
    return out


def cross_convection(a, b):
    return [
        base.radd(x, y)
        for x, y in zip(directional(a, b), directional(b, a))
    ]


def curl(v):
    return [
        base.radd(base.rdiff(v[2], 1), base.rscale(base.rdiff(v[1], 2), -1)),
        base.radd(base.rdiff(v[0], 2), base.rscale(base.rdiff(v[2], 0), -1)),
        base.radd(base.rdiff(v[1], 0), base.rscale(base.rdiff(v[0], 1), -1)),
    ]


def main():
    U = build_u()
    assert base.homogeneous_degrees(U) == {-1}

    # For U even and V_k odd, C(U,V_k) is even. Its curl must vanish
    # if pressure is to cancel it as a pure gradient.
    expected_x_numerators = (
        -486, -7680, 13608, 214272,
        -142560, -2755584, 1088640, 25485312,
    )
    for k, expected in enumerate(expected_x_numerators, start=1):
        Vk = build_v(k)
        C = cross_convection(U, Vk)
        assert base.homogeneous_degrees(C) == {-3 - 2 * k}
        # r^(4k+7) is an even radial denominator; the numerator is even.
        C_poly = [base.normalize_to_M(component, 4 * k + 7) for component in C]
        assert all(
            sum(exponents) == 2 * k + 4 and sum(exponents) % 2 == 0
            for poly in C_poly for exponents in poly
        )

        Z = curl(C)
        assert base.homogeneous_degrees(Z) == {-4 - 2 * k}
        Zx = base.normalize_to_M(Z[0], 4 * k + 9)
        numerator_at_111 = sum(Zx.values(), Q(0))
        assert numerator_at_111 == expected
        assert Zx
        print(f"k={k}: curl(C)_x(1,1,1) numerator={numerator_at_111}")

        # Every V_i x V_j convective term is odd, so it cannot cancel
        # the even U x V_k term in the momentum equation.
        for i in range(1, k):
            j = k - i
            Vi, Vj = build_v(i), build_v(j)
            Cij = cross_convection(Vi, Vj)
            assert base.homogeneous_degrees(Cij) == {-3 - 2 * k}
            Cij_poly = [base.normalize_to_M(component, 4 * k + 8) for component in Cij]
            assert all(
                sum(exponents) == 2 * k + 5 and sum(exponents) % 2 == 1
                for poly in Cij_poly for exponents in poly
            )

    # At k=1, r^13=(sqrt(3))^13=729*sqrt(3), so the exact
    # pointwise curl witness is -486/(729*sqrt(3))=-2/(3*sqrt(3)).
    assert Q(expected_x_numerators[0], 729) == Q(-2, 3)
    print("PASS: U x V_k momentum cross term is even and has nonzero curl for k=1..8")
    print("PASS: every V_i x V_j momentum cross term is odd for i+j=k<=8")
    print("PASS: no pressure gradient can cancel the prescribed U x V_1 correction")
    print("Scope: exact homogeneous-tail obstruction only; not a general Navier-Stokes no-blowup theorem.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational first correction and L=3 pressure-resonance check."""
from fractions import Fraction as Q

import check_dss_all_order_pressure_resonance as base
import check_dss_momentum_parity_obstruction as momentum


def p_add(a, b):
    out = dict(a)
    for e, c in b.items():
        out[e] = out.get(e, Q(0)) + c
        if out[e] == 0:
            del out[e]
    return out


def p_scale(a, c):
    return {e: c * v for e, v in a.items() if c * v}


def p_mul(a, b):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = tuple(x + y for x, y in zip(ea, eb))
            out[e] = out.get(e, Q(0)) + ca * cb
    return {e: c for e, c in out.items() if c}


def laplacian_scalar(f):
    out = {}
    for axis in range(3):
        out = base.radd(out, base.rdiff(base.rdiff(f, axis), axis))
    return out


def main():
    U = momentum.build_u()
    N00 = momentum.directional(U, U)

    # P0 = 2 z^2/r^4 - 1/r^2 solves Delta P0 = -div N00.
    P0 = {(0, 0, 2, 4): Q(2), (0, 0, 0, 2): Q(-1)}
    grad_p0 = [base.rdiff(P0, axis) for axis in range(3)]
    W1 = [base.radd(N00[i], grad_p0[i]) for i in range(3)]
    div_identity = base.radd(base.divergence(N00), laplacian_scalar(P0))
    assert base.normalize_to_M(div_identity, 10) == {}
    assert base.normalize_to_M(base.divergence(W1), 10) == {}

    # Explicit Cartesian W1:
    # (3x(r^2-4z^2), 3y(r^2-4z^2), 6z(r^2-2z^2))/r^6.
    x = {(1, 0, 0): Q(1)}
    y = {(0, 1, 0): Q(1)}
    z = {(0, 0, 1): Q(1)}
    x2, y2, z2 = p_mul(x, x), p_mul(y, y), p_mul(z, z)
    r2 = p_add(p_add(x2, y2), z2)
    expected_num = [
        p_scale(p_mul(x, p_add(r2, p_scale(z2, -4))), Q(3)),
        p_scale(p_mul(y, p_add(r2, p_scale(z2, -4))), Q(3)),
        p_scale(p_mul(z, p_add(r2, p_scale(z2, -2))), Q(6)),
    ]
    expected = [
        base.normalize_to_M({e + (6,): c for e, c in comp.items()}, 8)
        for comp in expected_num
    ]
    actual = [base.normalize_to_M(comp, 8) for comp in W1]
    assert actual == expected

    # Full pressure source at the next order: div div(U tensor W1 + W1 tensor U).
    S1 = base.double_divergence_cross(U, W1)
    S1_poly = base.normalize_to_M(S1, 15)

    rho2 = p_add(x2, y2)
    rho4 = p_mul(rho2, rho2)
    rho6 = p_mul(rho4, rho2)
    rho8 = p_mul(rho4, rho4)
    z4, z6, z8 = p_mul(z2, z2), p_mul(p_mul(z2, z2), z2), p_mul(p_mul(z2, z2), p_mul(z2, z2))
    angular_num = p_add(
        p_add(
            p_add(p_scale(rho8, 78), p_scale(p_mul(rho6, z2), 126)),
            p_add(p_scale(p_mul(rho4, z4), -90), p_scale(p_mul(rho2, z6), -246)),
        ),
        p_scale(z8, -108),
    )
    expected_s1 = p_mul(z, angular_num)
    assert S1_poly == expected_s1

    # On the unit sphere c=z/r, S1*r^6 = 78c - 186c^3
    # = -(168/5) P_1(c) -(372/5) P_3(c).
    # At k=1, L_1(eta P_3) = -7 P_3, so L_1 P_1 = -S_1
    # requires the secular pressure term -(372/35) eta P_3.
    p1_coeff = Q(-168, 5)
    p3_coeff = Q(-372, 5)
    assert p1_coeff - Q(3, 2) * p3_coeff == Q(78)
    assert Q(5, 2) * p3_coeff == Q(-186)
    secular = Q(-372, 35)
    assert Q(-7) * secular == Q(372, 5)

    print("PASS: P0 = 2 z^2/r^4 - 1/r^2 solves Delta P0 = -div((U.grad)U)")
    print("PASS: W1 = P((U.grad)U) is divergence-free and has the explicit Cartesian formula")
    print("PASS: the full U-W1 pressure source is exactly z*(78 rho^8 + 126 rho^6 z^2 - 90 rho^4 z^4 - 246 rho^2 z^6 - 108 z^8)/r^15")
    print("PASS: its L=3 coefficient is -372/5, forcing P1_res = -372/35 eta P3")
    print("CONCLUSION: this leading U has a nonzero first pressure resonance even with its actual first velocity correction.")
    print("Scope: obstruction for this leading profile under periodic similarity pressure; not a general blow-up theorem.")


if __name__ == "__main__":
    main()

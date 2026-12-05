#!/usr/bin/env python3
"""Exact-rational check of the global l=1 pressure dipole boundary identity.

The general identity is derived in
PRESSURE_DIPOLE_COMPATIBILITY_AND_R3_RESONANCE.md. This script checks an
axisymmetric homogeneous tail with a nonzero dipole, including the angular
pressure source, both forms of the boundary moment, and Q_1=M/(4*pi).
It is not a Navier--Stokes profile construction.
"""
from fractions import Fraction as F
import os


def add(a, b):
    n = max(len(a), len(b))
    return [
        (a[i] if i < len(a) else F(0))
        + (b[i] if i < len(b) else F(0))
        for i in range(n)
    ]


def scale(a, c):
    return [F(c) * x for x in a]


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def shift(a):
    return [F(0)] + list(a)


def deriv(a):
    return [F(i) * a[i] for i in range(1, len(a))] or [F(0)]


def integral_minus1_1(a):
    return sum(
        (F(2, i + 1) * x for i, x in enumerate(a) if i % 2 == 0),
        F(0),
    )


def legendre_polys(n):
    out = [[F(1)]]
    if n == 0:
        return out
    out.append([F(0), F(1)])
    for k in range(1, n):
        numerator = add(
            scale(shift(out[k]), F(2 * k + 1)),
            scale(out[k - 1], F(-k)),
        )
        out.append(scale(numerator, F(1, k + 1)))
    return out


def legendre_coefficients(poly, n):
    basis = legendre_polys(n)
    return [
        F(2 * ell + 1, 2) * integral_minus1_1(mul(poly, basis[ell]))
        for ell in range(n + 1)
    ]


def check_nonzero_dipole_tail():
    mu = [F(0), F(1)]
    g = [F(1), F(0), F(-1)]  # 1 - mu^2
    h = [F(1), F(3)]         # 1 + 3 mu
    A_r = [F(-3), F(2), F(9)]  # 9 mu^2 + 2 mu - 3
    P1 = [F(0), F(1)]
    P2 = [F(-1, 2), F(0), F(3, 2)]

    # A_T = grad_S(P1 + P2), so div_S A_T = -2 P1 - 6 P2.
    div_A_t = add(scale(P1, -2), scale(P2, -6))
    assert add(A_r, div_A_t) == [F(0)] * 3

    # H_A = -B_r + div_S B_T from spherical convection.
    B_r = add(
        scale(mul(A_r, A_r), -1),
        add(
            mul(mul(g, h), deriv(A_r)),
            scale(mul(g, mul(h, h)), -1),
        ),
    )
    mu_h_minus_3g = add(shift(h), scale(g, -3))
    div_B_t = scale(deriv(mul(mul(g, h), mu_h_minus_3g)), -1)
    H = add(scale(B_r, -1), div_B_t)
    assert H == [F(16), F(-54), F(-172), F(90), F(216)]

    # The degree-one source coefficient vanishes.
    assert integral_minus1_1(mul(mu, H)) == 0
    H_legendre = legendre_coefficients(H, 4)
    assert H_legendre == [
        F(28, 15), F(0), F(184, 21), F(36), F(1728, 35)
    ]

    # Non-resonant pressure coefficients from (Delta_S+2)Q_perp=-H.
    Q_perp = [
        None if ell == 1
        else -H_legendre[ell] / F(2 - ell * (ell + 1))
        for ell in range(5)
    ]
    assert Q_perp == [
        F(-14, 15), None, F(46, 21), F(18, 5), F(96, 35)
    ]

    # A_T,z = (1-mu^2)(1+3mu), |A_T|^2=(1-mu^2)(1+3mu)^2.
    A_t_z = mul(g, h)
    A_t_sq = mul(g, mul(h, h))
    A_z = add(mul(mu, A_r), A_t_z)

    # Direct boundary expression M_z = int(mu B_r - A_z A_r) dOmega.
    direct_integrand = add(
        mul(mu, B_r),
        scale(mul(A_z, A_r), -1),
    )
    direct_half = integral_minus1_1(direct_integrand)

    # Simplified identity M_z = -int(mu |A|^2 + 2 A_r A_T,z) dOmega.
    simplified_integrand = add(
        mul(mu, add(mul(A_r, A_r), A_t_sq)),
        scale(mul(A_r, A_t_z), 2),
    )
    simplified_half = -integral_minus1_1(simplified_integrand)

    assert direct_half == simplified_half == F(-8)
    # d_z = M_z/(4*pi) = (2*pi * (-8))/(4*pi) = -4.
    d_z = direct_half / 2
    assert d_z == F(-4)

    return H_legendre, Q_perp, d_z


def main():
    try:
        os.sched_setaffinity(0, {min(os.sched_getaffinity(0))})
    except (AttributeError, OSError, ValueError):
        pass
    H_legendre, Q_perp, d_z = check_nonzero_dipole_tail()
    print("PASS: exact global l=1 pressure dipole boundary identity")
    print("H Legendre coefficients:", H_legendre)
    print("Q_perp coefficients:", Q_perp)
    print("Q_1 coefficient d_z:", d_z)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational audit of cutoff flux scaling for a half-power tail.

For chi(rho)=1-10 rho^3+15 rho^4-6 rho^5 on [0,1], extended by
zero for rho>=1, set K=(rho chi^2)'.  This verifies
  integral_0^1 rho^(-1/2) K(rho) d rho
    = (1/2) integral_0^1 rho^(-1/2) chi(rho)^2 d rho
exactly, using rho=x^2.  It also isolates the universal logarithmic
coefficient for the borderline alpha=1 integral.

This is cutoff algebra only; it is not a PDE solver or profile certificate.
"""
from fractions import Fraction as F


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, v in enumerate(a):
        out[i] += v
    for i, v in enumerate(b):
        out[i] += v
    return trim(out)


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def derivative(p):
    return trim([F(i) * p[i] for i in range(1, len(p))] or [F(0)])


def integrate_0_1(p):
    return sum((c / F(i + 1) for i, c in enumerate(p)), F(0))


def compose_square(p):
    out = [F(0)] * (2 * len(p) - 1)
    for i, c in enumerate(p):
        out[2 * i] = c
    return trim(out)


def test_half_power_identity():
    chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
    chi_sq = mul(chi, chi)
    K = add(chi_sq, [F(0)] + derivative(chi_sq))
    # rho=x^2: rho^(-1/2) d rho = 2 dx.
    lhs = 2 * integrate_0_1(compose_square(K))
    rhs = F(1, 2) * 2 * integrate_0_1(compose_square(chi_sq))
    assert lhs == rhs
    assert lhs > 0
    return lhs, rhs


def test_borderline_log_coefficient():
    chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
    chi_sq = mul(chi, chi)
    K = add(chi_sq, [F(0)] + derivative(chi_sq))
    correction = K[:]
    correction[0] -= 1
    assert correction[0] == 0
    correction_over_rho = correction[1:]
    finite_part = integrate_0_1(correction_over_rho)
    assert K[0] == 1
    return finite_part, K[0]


if __name__ == "__main__":
    half_lhs, half_rhs = test_half_power_identity()
    finite_part, log_coefficient = test_borderline_log_coefficient()
    print(f"alpha=1/2 lhs: {half_lhs}")
    print(f"alpha=1/2 rhs: {half_rhs}")
    print(f"alpha=1/2 exact identity: {half_lhs == half_rhs}")
    print(f"alpha=1 finite-part correction: {finite_part}")
    print(f"alpha=1 universal log coefficient: {log_coefficient}")
    print("exact-rational cutoff scaling audit: PASS")

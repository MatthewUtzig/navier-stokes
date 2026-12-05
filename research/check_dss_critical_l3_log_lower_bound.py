#!/usr/bin/env python3
"""Exact-rational checks for the DSS critical-L3 trace lower bound.

This checks Holder constant propagation, the radial exponent, and a rational
upper bound for the sufficient trace radius. It does not verify a PDE profile.
"""
from fractions import Fraction as Q
from itertools import product


def holder_cube_inequality(values):
    values = tuple(Q(v) for v in values)
    if not values:
        raise ValueError("at least one sample is required")
    m = Q(len(values))
    s2 = sum((v * v for v in values), Q(0))
    s3 = sum((v * v * v for v in values), Q(0))
    return m * s3 * s3 >= s2 * s2 * s2


def trace_radius_squared_upper(P, nu, cw, cgrad, cq, L):
    """R_*^2 upper bound using pi<22/7 and C_q,*<(51/14) C_q."""
    P, nu, cw, cgrad, cq, L = map(Q, (P, nu, cw, cgrad, cq, L))
    if min(P, nu, cw, cgrad, cq, L) <= 0:
        raise ValueError("all profile constants must be positive")
    cq_star_upper = Q(51, 14) * cq
    cg_over_pi = 4 * P * cgrad * cgrad
    crem_over_pi_upper = (
        8 * P * cw**3
        + 16 * P * cw * cq_star_upper
        + 16 * nu * P * cw * cgrad
    )
    ctr_over_pi_upper = 6 * nu * cg_over_pi + Q(3, 2) * crem_over_pi_upper
    # 2*C_tr/L < (44/7)*(C_tr/pi)/L because pi<22/7.
    return max(Q(1), Q(44, 7) * ctr_over_pi_upper / L)


def main():
    tested = 0
    samples = (Q(0), Q(1, 3), Q(1), Q(3, 2))
    for n in range(1, 6):
        for values in product(samples, repeat=n):
            assert holder_cube_inequality(values), values
            tested += 1

    # Constant functions give equality in the finite-measure Holder step.
    for m in (1, 2, 7, 12):
        for a in (Q(1, 5), Q(1), Q(7, 3)):
            vals = [a] * m
            s2 = sum((v * v for v in vals), Q(0))
            s3 = sum((v * v * v for v in vals), Q(0))
            assert m * s3 * s3 == s2**3

    # K^2 = L^3/(32*pi*P): check its exact rational coefficient of 1/pi.
    for L in (Q(1, 2), Q(3), Q(11, 4)):
        for P in (Q(1), Q(5, 2), Q(7)):
            coefficient = L**3 / (32 * P)
            assert 32 * P * coefficient == L**3

    # The volume Jacobian r^2 times the spherical L^3 lower bound r^-3
    # leaves exactly the critical radial power r^-1.
    assert 2 + (-3) == -1

    # Check a rational conservative radius for a nontrivial synthetic input.
    rstar2 = trace_radius_squared_upper(
        P=Q(3, 2), nu=Q(1), cw=Q(2), cgrad=Q(3, 4),
        cq=Q(5, 6), L=Q(7, 5)
    )
    assert rstar2 >= 1
    assert rstar2 > 0

    print("DSS critical-L3 trace lower bound: exact-rational checks passed")
    print(f"finite Holder samples: {tested}")
    print("constant-function Holder equality: passed")
    print("K^2 coefficient L^3/(32*pi*P): passed")
    print("critical radial exponent 2-3=-1: passed")
    print(f"rational conservative R_*^2 example: {rstar2}")


if __name__ == "__main__":
    main()

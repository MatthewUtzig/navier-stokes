#!/usr/bin/env python3
"""Exact-rational checks for the DSS phase-overlap algebra.

This verifies only the scalar inequalities in Sections 3 and 7 of
DSS_ENERGY_CLASS_PHASE_OVERLAP_END_TO_END_20261205.md. It does not
certify any PDE profile, trace estimate, Sobolev constant, or solution tracking.
"""
from fractions import Fraction as F
from math import isqrt


def sqrt_fraction_exact(x: F) -> F:
    assert x >= 0
    n, d = isqrt(x.numerator), isqrt(x.denominator)
    assert n * n == x.numerator and d * d == x.denominator
    return F(n, d)


def phase_measure_lower_bound(K: F, Cw: F) -> F:
    assert K > 0 and Cw > 0
    # delta = K/(8*pi*Cw^3), with pi < 22/7.
    return K / (8 * F(22, 7) * Cw**3)


def radius_exponent(P: F, K_lower: F, M: F) -> F:
    assert P > 0 and K_lower > 0 and M > 0
    return 1 + 16 * P * M**3 / K_lower


def profile_threshold_cubed(P: F, K: F, exponent: F) -> F:
    return K * exponent / (2 * P)


def bad_time_measure_upper(C_loc: F, A: F, B: F, eta: F) -> F:
    assert C_loc > 0 and A >= 0 and B >= 0 and eta > 0
    # Markov + integrated interpolation:
    # |{||v||_3 >= eta}| <= C_loc*sqrt(A*B)/eta^2.
    return C_loc * sqrt_fraction_exact(A * B) / eta**2


def main() -> None:
    K, Cw, P, M = F(3, 7), F(5, 2), F(2, 3), F(4, 5)
    delta = phase_measure_lower_bound(K, Cw)
    assert delta > 0

    exponent = radius_exponent(P, K, M)
    threshold_cubed = profile_threshold_cubed(P, K, exponent)
    # The chosen radius makes the profile L^3 norm strictly larger than 2M.
    assert threshold_cubed > (2 * M) ** 3

    # Verify the stated sufficient condition implies bad-time measure <= delta/2
    # when eta=M/2. Choose exact-square moments for rational sqrt evaluation.
    C_loc, A, B = F(7, 5), F(1, 10**8), F(1, 10**4)
    lhs = 64 * C_loc**2 * A * B
    rhs = delta**2 * M**4
    assert lhs <= rhs
    bad = bad_time_measure_upper(C_loc, A, B, M / 2)
    assert bad <= delta / 2

    # Boundary/scaling checks.
    base = bad_time_measure_upper(C_loc, A, B, M / 2)
    assert bad_time_measure_upper(C_loc, A, B, M / 4) == 4 * base
    assert bad_time_measure_upper(C_loc, 4 * A, B, M / 2) == 2 * base
    assert bad_time_measure_upper(C_loc, A, 4 * B, M / 2) == 2 * base

    print("PASS: exact-rational DSS phase-overlap algebra")
    print(f"delta_lower={delta}")
    print(f"log_radius_exponent={exponent}")
    print(f"profile_threshold_cubed={threshold_cubed}")
    print(f"bad_time_bound={bad}")
    print("Scope: scalar algebra only; no profile or PDE theorem certified.")


if __name__ == "__main__":
    main()

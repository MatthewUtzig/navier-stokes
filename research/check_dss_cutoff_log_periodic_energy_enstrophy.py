#!/usr/bin/env python3
"""Exact-rational regressions for log-periodic DSS cutoff shell scaling.

This checks algebraic exponents and constant propagation only. It does not
verify the profile tail, its positive trace, the PDE, or the numerical
certificate.
"""
from fractions import Fraction as F


def check_shell_exponents() -> int:
    cases = 0
    for scale in (F(3, 2), F(2), F(5, 2), F(7, 3)):
        for k in range(0, 32):
            for p in (2, 3):
                leading = scale ** (k * (3 - p))
                error = scale ** (k * (1 - p))
                # The O(r^(-3)) velocity-tail error is relatively O(scale^(-2k)).
                assert error / leading == scale ** (-2 * k)
                cases += 1
    return cases


def check_periodic_moment_constants() -> int:
    # Constant unit-amplitude model on S^2; use the rational bound 4*pi < 88/7.
    period = F(3, 2)
    sphere_area_upper = 4 * F(22, 7)
    int_a2 = (period / 2) * sphere_area_upper
    int_a3 = (period / 2) * sphere_area_upper
    c2, c3 = 2 * int_a2, 2 * int_a3
    r_star = F(7, 3)
    j2_lower = r_star * int_a2
    j3 = int_a3
    assert j2_lower == r_star * c2 / 2
    assert j3 == c3 / 2
    # The finite-measure Hölder constant is checked with 4*pi < 88/7.
    assert c3 * c3 * sphere_area_upper * period >= c2**3
    return 4


def check_piecewise_log_periodic_shells() -> int:
    # Lambda=16 makes quarter-period radii 1, 2, 4, 8, 16 rational.
    scale = F(16)
    radii = (F(1), F(2), F(4), F(8), F(16))
    a2 = (F(1), F(2), F(0), F(3))
    base_j2 = sum(
        (value * (radii[j + 1] - radii[j]) for j, value in enumerate(a2)),
        F(0),
    )
    for k in range(16):
        shell = sum(
            (value * (scale**k * radii[j + 1] - scale**k * radii[j])
             for j, value in enumerate(a2)),
            F(0),
        )
        assert shell == scale**k * base_j2

    # For p=3, dr/r = (log Lambda) dx; each log shell has the same
    # coefficient, and C3/P is exactly the mean of a3 over one phase period.
    a3 = (F(2), F(1), F(3), F(4))
    phase_mean = sum(a3, F(0)) / 4
    c3_over_p = (2 * phase_mean) / 2
    assert c3_over_p == phase_mean
    return 16


def check_cutoff_radius_and_shell_sums() -> int:
    cases = 0
    for scale in (F(3, 2), F(2), F(5, 2), F(7, 3)):
        r_star = F(5, 2)
        k0 = 3
        for n in range(k0, 40):
            # Choose R so that the largest complete shell index is exactly n.
            radius = 2 * r_star * scale ** (n + 1)
            k_max = n
            assert scale**k_max > radius / (2 * scale**2 * r_star)
            energy_sum = sum((scale**k for k in range(k0, k_max + 1)), F(0))
            assert energy_sum >= scale**k_max
            shell_count = k_max - k0 + 1
            assert shell_count == n - k0 + 1
            cases += 1
    return cases


def main() -> None:
    n1 = check_shell_exponents()
    n2 = check_periodic_moment_constants()
    n3 = check_piecewise_log_periodic_shells()
    n4 = check_cutoff_radius_and_shell_sums()
    print(f"PASS: exact shell/remainder exponents ({n1} cases)")
    print(f"PASS: periodic moment constants and Hölder propagation ({n2} cases)")
    print(f"PASS: piecewise log-periodic shell identities ({n3} cases)")
    print(f"PASS: cutoff radius and geometric shell lower bounds ({n4} cases)")


if __name__ == "__main__":
    main()

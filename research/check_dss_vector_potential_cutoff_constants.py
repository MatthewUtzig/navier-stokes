#!/usr/bin/env python3
"""Exact-rational regression for explicit DSS vector-potential cutoff constants.

This checks algebra and scale bookkeeping only. The analytic inequalities are
proved in DSS_VECTOR_POTENTIAL_CUTOFF_EXPLICIT_CONSTANTS_20261205_GPT62.md.
"""
from fractions import Fraction as F


def c_eta(c0: F, c1: F, m1: F, m2: F) -> F:
    return 4 * c1 + 2 * m1 * c0 + m2 * c0 + 2 * m1 * (c0 + c1)


def c_eta_expanded(c0: F, c1: F, m1: F, m2: F) -> F:
    return 4 * c1 + 4 * m1 * c0 + 2 * m1 * c1 + m2 * c0


def k_eta_sq(c0: F, c1: F, m1: F, m2: F) -> F:
    c = c_eta(c0, c1, m1, m2)
    return F(11, 3) * c * c + F(88, 7) * c1 * c1


def l_eta_sq(c0: F, m1: F) -> F:
    return c0 * c0 * (F(44, 7) + F(11, 3) * (2 + m1) ** 2)


def check_shell_geometry() -> None:
    # |{R/2 <= |x| <= R}| = (7/6) pi R^3.
    assert F(4, 3) * (1 - F(1, 8)) == F(7, 6)
    # Rational replacements obtained from pi < 22/7.
    assert F(22, 7) * F(7, 6) == F(11, 3)
    assert F(22, 7) * 4 == F(88, 7)
    assert F(22, 7) * 2 == F(44, 7)


def check_algebra() -> int:
    cases = 0
    values = [F(1, 7), F(1, 3), F(1), F(5, 2), F(7)]
    for c0 in values:
        for c1 in values:
            for m1 in values:
                for m2 in values:
                    assert c_eta(c0, c1, m1, m2) == c_eta_expanded(
                        c0, c1, m1, m2
                    )
                    assert k_eta_sq(c0, c1, m1, m2) > 0
                    assert l_eta_sq(c0, m1) > 0
                    cases += 1
    return cases


def check_radius_and_energy_scaling() -> int:
    cases = 0
    values = [F(1, 9), F(1, 2), F(1), F(3), F(11, 4)]
    epsilons = [F(1, 20), F(1, 3), F(2), F(5)]
    for c0 in values:
        for c1 in values:
            for m1 in values:
                for m2 in values:
                    k2 = k_eta_sq(c0, c1, m1, m2)
                    l2 = l_eta_sq(c0, m1)
                    for eps in epsilons:
                        # Choose R = K_eta^2 / eps^2. Then K_eta^2/R = eps^2.
                        radius = k2 / (eps * eps)
                        assert radius > 0
                        assert k2 / radius <= eps * eps
                        # The squared cutoff-L2 upper bound scales like eps^-2.
                        energy_bound = l2 * radius
                        assert energy_bound == l2 * k2 / (eps * eps)
                        # Doubling R halves the squared H1 error and doubles L2^2.
                        assert k2 / (2 * radius) == (k2 / radius) / 2
                        assert l2 * (2 * radius) == 2 * energy_bound
                        cases += 1
    return cases


def main() -> None:
    check_shell_geometry()
    n1 = check_algebra()
    n2 = check_radius_and_energy_scaling()
    print(f"PASS: cutoff constants and shell geometry ({n1} exact cases)")
    print(f"PASS: radius threshold and energy scaling ({n2} exact cases)")


if __name__ == "__main__":
    main()

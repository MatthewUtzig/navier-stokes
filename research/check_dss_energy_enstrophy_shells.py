#!/usr/bin/env python3
"""Exact-rational checks for DSS energy/enstrophy shell sums."""
from fractions import Fraction as F


def energy_shell_sum(scale: F, n: int) -> F:
    return sum((scale**k for k in range(n)), F(0))


def enstrophy_shell_sum(scale: F, n: int) -> F:
    return sum((scale**(-k) for k in range(n)), F(0))


def check_shell_sums() -> int:
    cases = 0
    for scale in (F(3, 2), F(2), F(5, 2), F(7, 3)):
        for n in range(1, 25):
            e = energy_shell_sum(scale, n)
            g = enstrophy_shell_sum(scale, n)
            e_closed = (scale**n - 1) / (scale - 1)
            g_closed = (1 - scale**(-n)) / (1 - scale**-1)
            assert e == e_closed
            assert g == g_closed
            assert g >= 1
            assert g <= 1 / (1 - scale**-1)
            # The largest energy shell dominates the geometric sum up to a fixed factor.
            assert e >= scale ** (n - 1)
            assert e <= scale**n / (scale - 1)
            cases += 1
    return cases


def check_cutoff_annulus_scaling() -> int:
    cases = 0
    for radius in (F(2), F(5), F(11, 3), F(20)):
        # Velocity O(R^-1) on a volume O(R^3): L2^2 is O(R).
        velocity_l2_scale = radius**3 * radius**-2
        assert velocity_l2_scale == radius
        # Gradient O(R^-2) on a volume O(R^3): enstrophy is O(R^-1).
        gradient_l2_scale = radius**3 * radius**-4
        assert gradient_l2_scale == 1 / radius
        cases += 2
    return cases


def main() -> None:
    n1 = check_shell_sums()
    n2 = check_cutoff_annulus_scaling()
    print(f"PASS: exact DSS energy/enstrophy shell sums ({n1} cases)")
    print(f"PASS: cutoff-annulus L2/enstrophy scaling ({n2} cases)")


if __name__ == "__main__":
    main()

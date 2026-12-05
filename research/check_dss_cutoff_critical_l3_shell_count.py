#!/usr/bin/env python3
"""Exact-rational regression for the DSS cutoff critical-L3 shell count.

This checks geometric shell containment and the integer floor count only.
It does not prove the DSS identity or the analytic annular-mass equality.
"""
from fractions import Fraction as F


def shell_count(scale: F, base_radius: F, cutoff_radius: F) -> int:
    if scale <= 1 or base_radius <= 0 or cutoff_radius <= 0:
        raise ValueError("scale must exceed one and radii must be positive")
    count = 0
    while base_radius * scale ** (count + 1) <= cutoff_radius / 2:
        count += 1
    return count


def check_count_boundaries() -> int:
    cases = 0
    scales = [F(3, 2), F(2), F(5, 2), F(7, 3)]
    radii = [F(1, 3), F(1), F(5, 2)]
    for scale in scales:
        for base in radii:
            for n in range(0, 12):
                # Exactly n complete shells fit when R/2 = base * scale^n.
                cutoff = 2 * base * scale**n
                assert shell_count(scale, base, cutoff) == n
                # A radius just below the next shell boundary still has n shells.
                below_next = 2 * base * scale ** (n + 1) - F(1, 10**6)
                assert shell_count(scale, base, below_next) == n
                # At the next exact boundary, one additional shell fits.
                next_boundary = 2 * base * scale ** (n + 1)
                assert shell_count(scale, base, next_boundary) == n + 1
                cases += 3
    return cases


def check_monotonicity_and_stability_radius() -> int:
    cases = 0
    scales = [F(3, 2), F(2), F(5, 2)]
    bases = [F(1, 2), F(3, 2), F(4)]
    k_squared = [F(2, 3), F(5, 2), F(7)]
    epsilons = [F(1, 20), F(1, 5), F(1, 2)]
    for scale in scales:
        for base in bases:
            for k2 in k_squared:
                for eps in epsilons:
                    r_min = max(F(1), k2 / (eps * eps))
                    r_larger = 3 * r_min
                    n_min = shell_count(scale, base, r_min)
                    n_larger = shell_count(scale, base, r_larger)
                    assert n_larger >= n_min
                    # The cutoff stability error squared is <= eps^2 at R_min.
                    assert k2 / r_min <= eps * eps
                    cases += 1
    return cases


def main() -> None:
    n1 = check_count_boundaries()
    n2 = check_monotonicity_and_stability_radius()
    print(f"PASS: exact shell-count boundary cases ({n1})")
    print(f"PASS: monotonicity and stability-radius cases ({n2})")


if __name__ == "__main__":
    main()

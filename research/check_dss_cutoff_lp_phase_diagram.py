#!/usr/bin/env python3
"""Exact-rational regression for the DSS cutoff Lp geometric-series phase diagram.

Checks shell-count and geometric-sum algebra for rational scales and integer p.
It does not verify the DSS identity or the analytic PDE estimates.
"""
from fractions import Fraction as F


def shell_count(scale: F, base_radius: F, cutoff_radius: F) -> int:
    if scale <= 1 or base_radius <= 0 or cutoff_radius < 2 * base_radius:
        raise ValueError("require scale > 1 and cutoff_radius >= 2 * base_radius")
    count = 0
    while base_radius * scale ** (count + 1) <= cutoff_radius / 2:
        count += 1
    return count


def geometric_sum(scale: F, p: int, n: int) -> F:
    return sum((scale ** (k * (3 - p)) for k in range(n)), F(0))


def closed_sum(scale: F, p: int, n: int) -> F:
    q = scale ** (3 - p)
    if p == 3:
        return F(n)
    return (q**n - 1) / (q - 1)


def check_geometric_identities() -> int:
    cases = 0
    scales = [F(3, 2), F(2), F(5, 2), F(7, 3)]
    exponents = [1, 2, 3, 4, 6]
    for scale in scales:
        for p in exponents:
            for n in range(0, 16):
                assert geometric_sum(scale, p, n) == closed_sum(scale, p, n)
                cases += 1
    return cases


def check_shell_scaling_regimes() -> int:
    cases = 0
    scales = [F(3, 2), F(2), F(5, 2)]
    bases = [F(1, 3), F(1), F(5, 2)]
    for scale in scales:
        for base in bases:
            for n in range(1, 14):
                cutoff = 2 * base * scale**n
                count = shell_count(scale, base, cutoff)
                assert count == n
                for p in (1, 2):
                    s = geometric_sum(scale, p, count)
                    # For p<3, the final shell dominates up to a fixed ratio.
                    last = scale ** ((count - 1) * (3 - p))
                    assert s >= last
                    assert s <= last * (1 / (1 - scale ** (-(3 - p))))
                s3 = geometric_sum(scale, 3, count)
                assert s3 == count
                for p in (4, 6):
                    sp = geometric_sum(scale, p, count)
                    assert F(1) <= sp <= F(1) / (1 - scale ** (3 - p))
                cases += 1
    return cases


def main() -> None:
    n1 = check_geometric_identities()
    n2 = check_shell_scaling_regimes()
    print(f"PASS: exact geometric-sum identities ({n1} cases)")
    print(f"PASS: subcritical/critical/supercritical shell regimes ({n2} cases)")


if __name__ == "__main__":
    main()

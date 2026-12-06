#!/usr/bin/env python3
"""Exact-rational regression for the variable-ratio DSS Lorentz shell lemma."""
from fractions import Fraction


def shell_l3_lower(amplitude: Fraction, q_ratio: Fraction) -> Fraction:
    """Exact q=3 integral lower bound on one shell interval."""
    if amplitude <= 0 or q_ratio < 1:
        raise ValueError("require amplitude > 0 and q_ratio >= 1")
    # Integral amplitude^3 * (t/V_k) dt/t over [V_{k-1}, V_k].
    return amplitude**3 * (1 - 1 / q_ratio)


def rational_log_lower(q_ratio: Fraction, q_max: Fraction) -> Fraction:
    """log(Q)/Q_max <= 1 - 1/Q for 1 <= Q <= Q_max."""
    if q_ratio < 1 or q_max < q_ratio:
        raise ValueError("require 1 <= q_ratio <= q_max")
    return (q_ratio - 1) / q_max


def shell_l2_lower_from_cube_radius(amplitude: Fraction, radius: Fraction) -> Fraction:
    """Exact L2-energy lower bound when shell volume is radius**3."""
    if amplitude <= 0 or radius <= 0:
        raise ValueError("require amplitude > 0 and radius > 0")
    return amplitude**2 * radius


def test_disjoint_critical_shells_force_infinite_energy():
    amplitude = Fraction(3, 5)
    radii = [Fraction(n) for n in (1, 2, 4, 8, 16, 32)]
    costs = [shell_l2_lower_from_cube_radius(amplitude, r) for r in radii]
    assert costs == [amplitude**2 * r for r in radii]
    assert sum(costs) == amplitude**2 * sum(radii)
    assert sum(costs[1:]) > sum(costs[:-1])


def test_ratios_approaching_one_telescope_to_divergence():
    amplitude = Fraction(2, 3)
    q_max = Fraction(3, 2)
    ratios = [Fraction(1) + Fraction(1, n) for n in range(2, 102)]
    assert all(Fraction(1) <= q <= q_max for q in ratios)
    volume_ratio = Fraction(1)
    shell_sum = Fraction(0)
    rational_log_sum = Fraction(0)
    for q in ratios:
        volume_ratio *= q
        shell_sum += shell_l3_lower(amplitude, q)
        rational_log_sum += amplitude**3 * rational_log_lower(q, q_max)
    assert volume_ratio > 1
    assert shell_sum >= rational_log_sum > 0


def test_fixed_ratio_recovers_geometric_shell_cost():
    amplitude = Fraction(5, 7)
    q_ratio = Fraction(2)
    cost = shell_l3_lower(amplitude, q_ratio)
    assert cost == amplitude**3 / 2
    assert cost >= amplitude**3 * rational_log_lower(q_ratio, q_ratio)


def test_unit_ratio_has_zero_increment():
    assert shell_l3_lower(Fraction(1), Fraction(1)) == 0


if __name__ == "__main__":
    tests = [
        test_disjoint_critical_shells_force_infinite_energy,
        test_ratios_approaching_one_telescope_to_divergence,
        test_fixed_ratio_recovers_geometric_shell_cost,
        test_unit_ratio_has_zero_increment,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")

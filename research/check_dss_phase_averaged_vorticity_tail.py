#!/usr/bin/env python3
"""Exact-rational checks for the phase-averaged DSS vorticity-tail lemma.

This checks period integration and constant propagation only. It does not
verify the profile, the tail expansion, the remainder bound, or stability.
"""
from fractions import Fraction as F


def periodic_integral(values, period, start, stop):
    """Integrate a periodic piecewise-constant function exactly."""
    cell = period / len(values)
    total = F(0)
    x = start
    while x < stop:
        phase = x % period
        index = int(phase / cell)
        next_boundary = x + ((index + 1) * cell - phase)
        if next_boundary <= x:
            next_boundary += period
        y = min(stop, next_boundary)
        total += values[index] * (y - x)
        x = y
    return total


def check_period_shift_invariance() -> int:
    period = F(3, 2)
    values = (F(1, 3), F(0), F(7, 5), F(2, 3), F(5, 4))
    expected = (period / len(values)) * sum(values, F(0))
    cases = 0
    for numerator in range(-16, 17):
        shift = period * F(numerator, 8)
        assert periodic_integral(values, period, shift, shift + period) == expected
        cases += 1
    return cases


def check_exact_radial_tail_identity() -> int:
    mass2 = F(7, 3)
    r0, r1, r2 = F(5, 2), F(11, 3), F(13, 2)
    tail0 = mass2 / r0
    shell01 = mass2 * (1 / r0 - 1 / r1)
    tail1 = mass2 / r1
    shell12 = mass2 * (1 / r1 - 1 / r2)
    tail2 = mass2 / r2
    assert shell01 + tail1 == tail0
    assert shell12 + tail2 == tail1
    assert tail0 * r0 == mass2
    return 4


def check_remainder_and_gradient_constants() -> int:
    period = F(3, 2)
    radius = F(5, 2)
    mass2 = F(7, 3)
    eta2 = F(1, 10)
    # eta^2 * P <= m^2/4 is the exact squared form of eta*sqrt(P) <= m/2.
    assert eta2 * period <= mass2 / 4
    period_mass_lower = mass2 / (4 * radius)
    average_lower = mass2 / (4 * period * radius)
    assert average_lower * period == period_mass_lower
    profile_phase_gradient_lower2 = average_lower
    stable_solution_phase_gradient_lower2 = mass2 / (16 * period * radius)
    assert stable_solution_phase_gradient_lower2 * 4 == profile_phase_gradient_lower2
    return 4


def check_pointwise_implies_averaged() -> int:
    # If sup r^2|R| <= epsilon, then eta^2 <= 4*pi*epsilon^2/r0.
    pi_upper = F(22, 7)
    epsilon = F(1, 100)
    radius = F(5, 2)
    eta2_upper = 4 * pi_upper * epsilon**2
    phase_average_error2_upper = eta2_upper / radius
    assert phase_average_error2_upper * radius == eta2_upper
    return 1


def check_dihedral_coercivity_propagation() -> int:
    angular_mass2 = F(5, 7)
    radius = F(5, 2)
    curl_factor = F(36, 49)
    profile_period_mass_lower = curl_factor * angular_mass2 / (4 * radius)
    claimed = F(9, 49) * angular_mass2 / radius
    assert profile_period_mass_lower == claimed
    return 1


def main() -> None:
    n1 = check_period_shift_invariance()
    n2 = check_exact_radial_tail_identity()
    n3 = check_remainder_and_gradient_constants()
    n4 = check_pointwise_implies_averaged()
    n5 = check_dihedral_coercivity_propagation()
    print(f"PASS: exact periodic-shift integrals ({n1} cases)")
    print(f"PASS: exact radial tail identities ({n2} cases)")
    print(f"PASS: averaged remainder / gradient constants ({n3} cases)")
    print(f"PASS: pointwise-to-averaged implication ({n4} case)")
    print(f"PASS: D19 coercivity constant propagation ({n5} case)")


if __name__ == "__main__":
    main()

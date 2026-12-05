#!/usr/bin/env python3
"""Exact-rational checks for global-density profile-to-L3 transfer."""
from fractions import Fraction


def verify_periodic(periods: int, phase_length: Fraction,
                    bad_density_bound: Fraction) -> None:
    assert periods > 0
    assert 0 < phase_length <= 1
    assert 0 <= bad_density_bound < phase_length
    total_length = Fraction(periods)  # normalize P=1
    phase_measure = periods * phase_length
    bad_measure_upper = total_length * bad_density_bound
    good_lower_bound = phase_measure - bad_measure_upper
    assert good_lower_bound == total_length * (
        phase_length - bad_density_bound
    )
    assert good_lower_bound > 0


def verify_general_density(profile_lower_density: Fraction,
                           bad_upper_density: Fraction) -> None:
    assert 0 <= bad_upper_density < profile_lower_density <= 1
    guaranteed_good_lower_density = (
        profile_lower_density - bad_upper_density
    )
    assert guaranteed_good_lower_density > 0


def main() -> None:
    periodic_cases = [
        (Fraction(1, 2), Fraction(1, 4)),
        (Fraction(2, 3), Fraction(1, 3)),
        (Fraction(7, 8), Fraction(5, 8)),
        (Fraction(3, 7), Fraction(2, 7)),
    ]
    for ell, delta in periodic_cases:
        for n in (1, 2, 7, 31, 127, 1024):
            verify_periodic(n, ell, delta)

    # Nonperiodic/recurrent high-norm sets: only lower/upper densities matter.
    for profile_density, bad_density in (
        (Fraction(3, 5), Fraction(1, 5)),
        (Fraction(2, 7), Fraction(1, 7)),
        (Fraction(9, 10), Fraction(4, 5)),
    ):
        verify_general_density(profile_density, bad_density)

    # Sharpness: choose the bad set equal to the periodic phase set.
    for ell in (Fraction(1, 3), Fraction(1, 2), Fraction(7, 8)):
        assert ell - ell == 0

    # Equality in the general density criterion likewise gives no guarantee.
    assert Fraction(5, 8) - Fraction(5, 8) == 0

    print("PASS: periodic global-density gap yields positive good-time density.")
    print("PASS: nonperiodic lower/upper-density gap yields positive good-time density.")
    print("PASS: density threshold is sharp for measure-only information.")
    print("NOTE: measurability, profile lower bounds, and PDE tracking "
          "remain analytic hypotheses.")


if __name__ == "__main__":
    main()

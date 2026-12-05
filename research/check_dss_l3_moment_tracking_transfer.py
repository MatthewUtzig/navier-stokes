#!/usr/bin/env python3
"""Exact-rational checks for the Cesaro moment-to-density criterion."""
from fractions import Fraction


def verify_moment_to_density(rho: Fraction, moment_average: Fraction,
                             threshold: Fraction, q: int = 2) -> None:
    assert 0 < rho <= 1
    assert moment_average >= 0
    assert threshold > 0
    # threshold is (M/2)^q; Markov gives bad density <= moment/threshold.
    assert moment_average < threshold * rho
    bad_density_bound = moment_average / threshold
    good_density_lower_bound = rho - bad_density_bound
    assert good_density_lower_bound > 0


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(1, 8), Fraction(1, 2)),
        (Fraction(2, 3), Fraction(1, 6), Fraction(1, 2)),
        (Fraction(3, 7), Fraction(1, 7), Fraction(1, 2)),
    ]
    for rho, moment, threshold in cases:
        verify_moment_to_density(rho, moment, threshold)

    # Equality is sharp: Markov permits all profile times to be bad.
    rho = Fraction(3, 5)
    threshold = Fraction(4, 1)
    moment_at_threshold = threshold * rho
    assert moment_at_threshold / threshold == rho
    assert rho - moment_at_threshold / threshold == 0

    print("PASS: strict Cesaro moment threshold yields positive good-time density.")
    print("PASS: equality gives zero guaranteed good-time density.")
    print("NOTE: moment control for a Navier-Stokes tracking error remains open.")


if __name__ == "__main__":
    main()

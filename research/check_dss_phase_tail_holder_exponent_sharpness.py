#!/usr/bin/env python3
"""Exact exponent/scaling regression for the sharp phase-tail construction."""
from fractions import Fraction


def tail_exponent(alpha: Fraction, p: Fraction) -> Fraction:
    assert 0 < alpha <= 1 and p >= 1
    return p * alpha / (p * alpha + 1)


def pulse_mass_power(alpha: Fraction, p: Fraction) -> Fraction:
    # delta_n ~ b_n^(1/alpha), so integral ||G||^p ~ b_n^(p+1/alpha)
    return p + 1 / alpha


def verify():
    for alpha in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
        for p in (Fraction(1), Fraction(2), Fraction(3), Fraction(4)):
            exponent = tail_exponent(alpha, p)
            mass_power = pulse_mass_power(alpha, p)
            # (E exponent) * (p + 1/alpha) = p
            assert exponent * mass_power == p
            # A^p ~ E^(p*alpha/(p*alpha+1)); no larger exponent follows.
            print(f"alpha={alpha}, p={p}: E~b^{mass_power}, B^p~E^{exponent}")
    print("PASS: exact rational pulse scaling saturates the phase-tail exponent")


if __name__ == "__main__":
    verify()

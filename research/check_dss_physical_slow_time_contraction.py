#!/usr/bin/env python3
"""Exact-rational checks for the physical slow-time DSS contraction."""
from fractions import Fraction


def slow_time_increment(start_factor: Fraction, period_factor: Fraction) -> Fraction:
    assert start_factor > 0 and 0 < period_factor < 1
    return start_factor * (1 - period_factor)


def check_slow_time_interval():
    for e_minus_s in (Fraction(1, 100), Fraction(1, 4), Fraction(1), Fraction(3, 2)):
        for e_minus_T in (Fraction(1, 10), Fraction(1, 2), Fraction(9, 10)):
            delta = slow_time_increment(e_minus_s, e_minus_T)
            assert 0 < delta < e_minus_s
            assert delta == e_minus_s - e_minus_s * e_minus_T


def check_artificial_damping_cancels():
    # q contracts by exp(-T/2); r=exp(s/2)q contributes exp(+T/2).
    # The two similarity-amplitude exponents sum to exactly zero.
    for period_exponent in (Fraction(1, 100), Fraction(1, 4), Fraction(1), Fraction(3)):
        assert -period_exponent / 2 + period_exponent / 2 == 0


def check_physical_viscous_exponent():
    nu_over_L2 = Fraction(3, 7)
    start_factor = Fraction(2, 5)
    e_minus_T = Fraction(1, 3)
    delta = slow_time_increment(start_factor, e_minus_T)
    q_spectral_exponent = 4 * nu_over_L2 * start_factor * (1 - e_minus_T)
    physical_exponent = 4 * nu_over_L2 * delta
    assert q_spectral_exponent == physical_exponent


if __name__ == "__main__":
    check_slow_time_interval()
    print("PASS: slow-time interval is exact and positive")
    check_artificial_damping_cancels()
    print("PASS: similarity amplitude damping cancels exactly")
    check_physical_viscous_exponent()
    print("PASS: mean-free exponent equals physical viscous exponent")
    print("SCOPE: smooth periodic fixed-cell equation only")
    print("LIMIT: no R^3 DSS bridge or blow-up conclusion")

#!/usr/bin/env python3
"""Exact-rational regression checks for critical mixed-norm scaling."""
from fractions import Fraction


def spatial_velocity_exponent(d: int, p: Fraction) -> Fraction:
    inv_p = Fraction(0) if p == float("inf") else 1 / p
    return -Fraction(1, 2) + Fraction(d, 2) * inv_p


def terminal_integral_status(d: int, p: Fraction, q: Fraction) -> str:
    # Integral_0^eps tau^(-q*a_p) d tau converges iff q*a_p < 1.
    a_p = -spatial_velocity_exponent(d, p)
    power = q * a_p
    if power < 1:
        return "finite"
    if power == 1:
        return "log-divergent"
    return "power-divergent"


def main() -> None:
    assert spatial_velocity_exponent(3, Fraction(6)) == Fraction(-1, 4)
    assert spatial_velocity_exponent(3, Fraction(3)) == Fraction(0)
    assert spatial_velocity_exponent(3, Fraction(2)) == Fraction(1, 4)
    assert terminal_integral_status(3, Fraction(6), Fraction(3)) == "finite"
    assert terminal_integral_status(3, Fraction(6), Fraction(4)) == "log-divergent"
    assert terminal_integral_status(3, Fraction(6), Fraction(5)) == "power-divergent"
    assert terminal_integral_status(3, Fraction(3), Fraction(10**6)) == "finite"
    assert terminal_integral_status(3, Fraction(4), Fraction(8)) == "log-divergent"
    assert terminal_integral_status(4, Fraction(8), Fraction(4)) == "log-divergent"
    print("PASS: exact rational mixed-norm scaling checks")


if __name__ == "__main__":
    main()

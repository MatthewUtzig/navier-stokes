#!/usr/bin/env python3
"""Exact exponent/constant regression checks for the DSS Lorentz-tail note."""
from fractions import Fraction


def radial_power_integrable_at_infinity(p: Fraction) -> bool:
    # Integral_R^infinity r^(2-p) dr converges iff 2-p < -1.
    return Fraction(2) - p < -1


def radial_tail_primitive_exponent(p: Fraction) -> Fraction:
    # For p>3, integral_R^infinity r^(2-p) dr = R^(3-p)/(p-3).
    if not radial_power_integrable_at_infinity(p):
        raise ValueError("tail integral does not converge")
    return Fraction(3) - p


def weak_l3_distribution_exponent() -> int:
    # |{x: C/|x| > lambda}| is bounded by (4*pi/3) C^3 lambda^-3.
    return 3


def main() -> None:
    assert not radial_power_integrable_at_infinity(Fraction(2))
    assert not radial_power_integrable_at_infinity(Fraction(3))
    assert radial_power_integrable_at_infinity(Fraction(4))
    assert radial_tail_primitive_exponent(Fraction(4)) == -1
    assert radial_tail_primitive_exponent(Fraction(5)) == -2
    assert weak_l3_distribution_exponent() == 3
    # The strong-L3 radial integral is exactly logarithmic.
    assert Fraction(2) - Fraction(3) == -1
    print("PASS: p<=3 exterior divergence threshold; p>3 convergence exponent")
    print("PASS: p=3 logarithmic endpoint; weak-L3 distribution exponent is 3")
    print("LIMIT: algebraic regression only; no profile or PDE hypothesis is verified")


if __name__ == "__main__":
    main()

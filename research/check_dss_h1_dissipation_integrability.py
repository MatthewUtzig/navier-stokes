#!/usr/bin/env python3
"""Exact-rational checks for DSS H1 blow-up/dissipation integrability."""
from fractions import Fraction


def time_integral_power(gamma: Fraction, epsilon: Fraction) -> Fraction | None:
    """Integral_0^epsilon tau**(-2 gamma) d tau; None means logarithmic divergence."""
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    exponent = 1 - 2 * gamma
    if exponent == 0:
        return None
    if exponent < 0:
        raise ValueError("integral diverges for gamma >= 1/2")
    return epsilon ** exponent / exponent


def test_quarter_power_rate_has_finite_dissipation():
    assert time_integral_power(Fraction(1, 4), Fraction(1, 16)) == Fraction(1, 2)


def test_general_subcritical_exponent():
    assert time_integral_power(Fraction(1, 3), Fraction(1, 64)) == Fraction(3, 4)


def test_half_power_is_logarithmic():
    assert time_integral_power(Fraction(1, 2), Fraction(1, 16)) is None


def test_supercritical_exponent_is_rejected():
    try:
        time_integral_power(Fraction(3, 4), Fraction(1, 16))
    except ValueError:
        pass
    else:
        raise AssertionError("gamma > 1/2 must diverge")


def test_integral_scales_as_sqrt_epsilon_for_quarter_power():
    small = time_integral_power(Fraction(1, 4), Fraction(1, 256))
    large = time_integral_power(Fraction(1, 4), Fraction(1, 16))
    assert large == 4 * small


if __name__ == "__main__":
    tests = [
        test_quarter_power_rate_has_finite_dissipation,
        test_general_subcritical_exponent,
        test_half_power_is_logarithmic,
        test_supercritical_exponent_is_rejected,
        test_integral_scales_as_sqrt_epsilon_for_quarter_power,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")

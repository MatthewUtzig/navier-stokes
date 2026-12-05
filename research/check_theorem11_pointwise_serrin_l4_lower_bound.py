#!/usr/bin/env python3
"""Exact-rational algebra checks for the pointwise Serrin-L4 lower bound.

This checks only the threshold algebra and similarity exponents. It does not
verify the profile enstrophy floor, the PDE, or Theorem 1.1.
"""
from fractions import Fraction


def coefficient(eta: Fraction) -> Fraction:
    if not Fraction(0) < eta < Fraction(1):
        raise ValueError("eta must lie strictly between zero and one")
    return (1 - eta) ** 8


def onset_decay_fraction(error_to_profile_ratio: Fraction, eta: Fraction) -> Fraction:
    """Upper bound for exp(-kappa*s_eta), with s_eta=(1/kappa)[log(R/eta)]_+."""
    if error_to_profile_ratio < 0:
        raise ValueError("error/profile ratio must be nonnegative")
    if not Fraction(0) < eta < Fraction(1):
        raise ValueError("eta must lie strictly between zero and one")
    if error_to_profile_ratio == 0:
        return Fraction(1)
    return min(Fraction(1), eta / error_to_profile_ratio)


def check_onset_absorption() -> None:
    etas = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8),
            Fraction(1, 16), Fraction(1, 32)]
    ratios = [Fraction(0), Fraction(1, 8), Fraction(1, 2),
              Fraction(1), Fraction(2), Fraction(10), Fraction(100)]
    for eta in etas:
        for ratio in ratios:
            decay = onset_decay_fraction(ratio, eta)
            assert ratio * decay <= eta
            assert 0 < coefficient(eta) < 1
    values = [coefficient(eta) for eta in etas]
    assert values == sorted(values)
    assert values[-1] > values[0]


def check_similarity_scaling() -> None:
    # u = tau^(-1/2) U and dx = tau^(3/2) dy.
    velocity_amplitude_exponent = Fraction(-1, 2)
    jacobian_exponent = Fraction(3, 2)
    l4_fourth_power_exponent = 4 * velocity_amplitude_exponent + jacobian_exponent
    l4_norm_exponent = l4_fourth_power_exponent / 4
    l4_eighth_power_exponent = 2 * l4_fourth_power_exponent

    assert l4_fourth_power_exponent == Fraction(-1, 2)
    assert l4_norm_exponent == Fraction(-1, 8)
    assert l4_eighth_power_exponent == Fraction(-1, 1)
    assert Fraction(2, 8) + Fraction(3, 4) == 1


def check_integrated_lower_bound() -> None:
    # Integral of c/(T-t) from t_eta to t is c*log((T-t_eta)/(T-t)).
    # The coefficient is positive for every admissible eta.
    for eta in (Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)):
        c = coefficient(eta)
        assert c > 0
        assert c < 1


def main() -> None:
    check_onset_absorption()
    check_similarity_scaling()
    check_integrated_lower_bound()
    print("PASS: onset absorption, exact similarity exponents, and Serrin scaling")


if __name__ == "__main__":
    main()

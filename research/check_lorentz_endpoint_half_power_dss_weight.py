#!/usr/bin/env python3
"""Exact-rational algebra checks for the half-power DSS weight.

This checks scalar weight formulas, weak-L6 envelope exponents, Lorentz
exponent bookkeeping, the positive-coercivity threshold, and profile-tail
integrability. It does not numerically verify Lorentz embeddings, the PDE
identity, a profile, or the missing Appendix B certificate.
"""
from fractions import Fraction as F


def drift_ratio(t: F) -> F:
    return 1 - F(1, 2) * t / (1 + t)


def laplacian_ratio_scaled(t: F) -> F:
    # R^2 * Delta(phi_R) / phi_R for alpha=1/2.
    return F(1, 2) * (3 + F(3, 2) * t) / (1 + t) ** 2


def weak_l6_envelope_reduction(t: F) -> bool:
    # With t=(r/R)^2, the pointwise envelope inequality reduces to
    # t^3 <= (1+t)^3 after raising positive quantities to the fourth power.
    return t**3 <= (1 + t) ** 3


def coercivity_coefficient(nu: F, radius_squared: F) -> F:
    return F(1, 8) - F(3, 4) * nu / radius_squared


def check_weight_coefficients() -> int:
    checked = 0
    for i in range(0, 1001):
        t = F(i, 37)
        assert drift_ratio(t) >= F(1, 2)
        assert 0 <= laplacian_ratio_scaled(t) <= F(3, 2)
        checked += 1
    return checked


def check_weak_l6_envelope() -> int:
    checked = 0
    for i in range(1, 1001):
        t = F(i, 19)
        assert weak_l6_envelope_reduction(t)
        checked += 1
    return checked


def check_lorentz_exponents() -> None:
    # Omega in L^(3,2) implies Omega^2 in L^(3/2,1).
    assert F(1, 3) + F(1, 3) == F(2, 3)
    assert F(1, 2) + F(1, 2) == F(1, 1)
    # U in L^(6,infinity), Omega^2 in L^(3/2,1):
    # product lies in L^(6/5,1), dual to weak L^6.
    assert F(1, 6) + F(2, 3) == F(5, 6)
    assert F(5, 6) == 1 / F(6, 5)
    assert F(1, 6) + F(5, 6) == 1


def check_positive_radius_threshold() -> int:
    checked = 0
    for nu in (F(1, 100), F(1, 4), F(1), F(3), F(17, 2)):
        threshold = 6 * nu
        assert coercivity_coefficient(nu, threshold) == 0
        assert coercivity_coefficient(nu, threshold + 1) > 0
        assert coercivity_coefficient(nu, threshold / 2) < 0
        checked += 1
    return checked


def check_profile_tail_integrability() -> None:
    # For |Omega|=O(r^-2), |grad Omega|=O(r^-3), and phi=O(r^1/2),
    # the radial integrands are O(r^-3/2) and O(r^-7/2).
    assert F(1, 2) - 4 + 2 == F(-3, 2)
    assert F(1, 2) - 6 + 2 == F(-7, 2)
    assert F(-3, 2) < -1
    assert F(-7, 2) < -1
    # Weighted stretching: phi * |Omega|^2 * |S| * r^2,
    # with |S|=O(r^-2), has the same r^-7/2 radial exponent.
    assert F(1, 2) - 4 - 2 + 2 == F(-7, 2)


def main() -> None:
    weight_cases = check_weight_coefficients()
    weak_l6_cases = check_weak_l6_envelope()
    check_lorentz_exponents()
    radius_cases = check_positive_radius_threshold()
    check_profile_tail_integrability()
    print(
        "PASS: half-power drift/Laplacian bounds "
        f"({weight_cases} exact-rational cases), "
        f"weak-L6 envelope ({weak_l6_cases} cases), "
        f"Lorentz exponent bookkeeping, "
        f"coercivity radius ({radius_cases} cases), "
        "and smooth-profile tail integrability"
    )


if __name__ == "__main__":
    main()

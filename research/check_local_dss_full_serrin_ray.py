#!/usr/bin/env python3
"""Exact-rational scaling checks for the local DSS Serrin-region result.

This checks exponent algebra and finite-measure embedding signs only.
It does not verify the profile, orbit, rotation covariance, transfer estimate,
numerical certificate, or PDE solution.
"""
from fractions import Fraction as F


def serrin_critical_q(p: F) -> F:
    if p <= 3:
        raise ValueError("finite Serrin time exponent requires p > 3")
    return 2 * p / (p - 3)


def similarity_lp_exponent(p: F) -> F:
    if p <= 0:
        raise ValueError("spatial exponent must be positive")
    return -F(1, 2) + F(3, 2) / p


def local_l6_to_lp_embedding_power(p: F) -> F:
    """Exponent in ||f||_Lp <= |B_R|^(1/p-1/6) ||f||_L6."""
    if not 0 < p <= 6:
        raise ValueError("finite-ball L6-to-Lp embedding requires 0 < p <= 6")
    return F(1, p) - F(1, 6)


def finite_volume_lower_bound_power(p: F) -> F:
    """Exponent in |B_(R sqrt(tau))|^(1/p-1/6) ||u||_L6."""
    if p < 6:
        raise ValueError("finite-volume L6-to-Lp lower bound requires p >= 6")
    return F(-1, 4) + F(3, 2) * (F(1, p) - F(1, 6))


def check_local_profile_range() -> int:
    cases = (F(31, 10), F(7, 2), F(4), F(9, 2), F(5), F(59, 10), F(6))
    for p in cases:
        q_c = serrin_critical_q(p)
        alpha = similarity_lp_exponent(p)
        assert local_l6_to_lp_embedding_power(p) >= 0
        assert alpha < 0
        assert q_c * alpha == -1
        assert F(2, 1) / q_c + F(3, 1) / p == 1
    return len(cases)


def check_finite_volume_range() -> int:
    cases = (F(6), F(8), F(12), F(24), F(100), F(1000))
    for p in cases:
        q_c = serrin_critical_q(p)
        derived = finite_volume_lower_bound_power(p)
        expected = similarity_lp_exponent(p)
        assert derived == expected
        assert q_c * derived == -1
        assert F(2, 1) / q_c + F(3, 1) / p == 1
    return len(cases)


def check_admissible_finite_q_region() -> int:
    checked = 0
    for p in (F(31, 10), F(7, 2), F(4), F(5), F(6), F(8), F(12), F(30)):
        q_c = serrin_critical_q(p)
        alpha = similarity_lp_exponent(p)
        for factor in (F(1), F(5, 4), F(2), F(3)):
            q = factor * q_c
            gamma = q / q_c - 1
            assert q >= q_c
            assert gamma >= 0
            assert F(2, 1) / q + F(3, 1) / p <= 1
            assert -(q * alpha + 1) == gamma
            if factor == 1:
                assert gamma == 0
            else:
                assert gamma > 0
            checked += 1
    return checked


def check_infinite_p_region() -> int:
    checked = 0
    alpha = F(-1, 2)
    for q in (F(2), F(3), F(4), F(8), F(20)):
        gamma = q / 2 - 1
        assert gamma >= 0
        assert F(2, 1) / q <= 1
        assert -(q * alpha + 1) == gamma
        checked += 1
    return checked


def check_endpoints() -> None:
    # p=3 has alpha=0, so this local argument supplies only a positive floor.
    assert similarity_lp_exponent(F(3)) == 0
    try:
        serrin_critical_q(F(3))
    except ValueError:
        pass
    else:
        raise AssertionError("p=3 must remain the q=infinity endpoint")

    # For every fixed p>3, alpha<0 gives pointwise divergence when q=infinity.
    for p in (F(31, 10), F(4), F(6), F(20)):
        assert similarity_lp_exponent(p) < 0

    # At p=infinity the lower-bound exponent is -1/2 and q_c=2.
    assert F(2) * F(-1, 2) + 1 == 0



def check_invalid_interpolation_counterexample() -> int:
    # For f_eps(x)=eps^(-1/2) phi(x/eps), L6 is fixed,
    # Linfinity grows, and Lp vanishes when 3<p<6.
    cases = (F(7, 2), F(4), F(9, 2), F(5), F(11, 2))
    for p in cases:
        lp_power = F(3, 1) / p - F(1, 2)
        assert lp_power > 0
    assert F(3, 6) - F(1, 2) == 0
    assert F(-1, 2) < 0
    return len(cases)


def main() -> None:
    low = check_local_profile_range()
    high = check_finite_volume_range()
    finite = check_admissible_finite_q_region()
    infinite = check_infinite_p_region()
    check_endpoints()
    spike = check_invalid_interpolation_counterexample()
    print(f"PASS: {low} local-profile cases (3 < p <= 6)")
    print(f"PASS: {high} finite-volume cases (p >= 6)")
    print(f"PASS: {finite} finite-p Serrin-admissible q cases (q >= q_c)")
    print(f"PASS: {infinite} p=infinity Serrin-admissible q cases (q >= 2)")
    print("PASS: q=infinity pointwise divergence for p>3")
    print("PASS: p=3,q=infinity endpoint correctly excluded")
    print(f"PASS: {spike} concentrating-spike cases refute the false L6/Linfinity lower-bound shortcut")


if __name__ == "__main__":
    main()

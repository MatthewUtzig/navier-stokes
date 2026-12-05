#!/usr/bin/env python3
"""Exact-rational onset time for transferring a DSS profile rate through stability."""
from fractions import Fraction
from math import isqrt


def q(value, label):
    if isinstance(value, (bool, float)):
        raise ValueError(f"{label}: float/bool is not an exact proof input")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label}: invalid rational") from exc


def sqrt_lower(value, bits):
    n = (value.numerator << (2 * bits)) // value.denominator
    return Fraction(isqrt(n), 1 << bits)


def sqrt_upper(value, bits):
    scale = 1 << (2 * bits)
    n = (value.numerator * scale) // value.denominator
    k = isqrt(n)
    if Fraction(k * k, scale) < value:
        k += 1
    return Fraction(k, 1 << bits)


def certify(a, L, P, Cg, kappa, s0, bits=64):
    a, L, P, Cg, kappa, s0 = (
        q(a, "a"), q(L, "L"), q(P, "P"),
        q(Cg, "Cg"), q(kappa, "kappa"), q(s0, "s0")
    )
    if min(a, L, P, kappa) <= 0 or min(Cg, s0) < 0:
        raise ValueError("a,L,P,kappa positive; Cg,s0 nonnegative")
    lower_sq = Fraction(3) * a**3 / (256 * L * (1 + 2 * L * P))
    upper_sq = Fraction(88, 21) * L**2
    c_lo = sqrt_lower(lower_sq, bits)
    c_hi = sqrt_upper(upper_sq, bits)
    if c_lo <= 0:
        raise ValueError("increase dyadic precision for a positive lower enclosure")
    required_time = max(Fraction(0), (2 * Cg / c_lo - 1) / kappa)
    s1 = max(s0, required_time)
    lower_physical = c_lo / 2
    upper_physical = c_hi + Cg
    if lower_physical > upper_physical:
        raise ValueError("inconsistent lower/upper rate inputs")
    return {
        "profile_gradient_lower_dyadic": c_lo,
        "profile_gradient_upper_dyadic": c_hi,
        "similarity_time_onset": s1,
        "physical_gradient_lower_coefficient": lower_physical,
        "physical_gradient_upper_coefficient": upper_physical,
    }


def main():
    out = certify("1", "1", "1", "1", "1", "0", bits=32)
    assert out["profile_gradient_lower_dyadic"] == Fraction(1, 16)
    assert out["profile_gradient_upper_dyadic"] ** 2 >= Fraction(88, 21)
    assert out["similarity_time_onset"] == 31
    assert out["physical_gradient_lower_coefficient"] == Fraction(1, 32)
    assert out["physical_gradient_upper_coefficient"] >= out["physical_gradient_lower_coefficient"]
    print("PASS: certified profile-rate enclosures")
    print("PASS: explicit stability onset time")
    print("PASS: transferred physical gradient coefficients")
    print("PASS:", {k: str(v) for k, v in out.items()})
    for bad in (("0", "1", "1", "1", "1", "0"),
                ("1", "0", "1", "1", "1", "0"),
                ("1", "1", "0", "1", "1", "0"),
                ("1", "1", "1", "-1", "1", "0"),
                ("1", "1", "1", "1", "0", "0"),
                (1.0, "1", "1", "1", "1", "0")):
        try:
            certify(*bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid input accepted: {bad!r}")
    print("PASS: invalid inputs rejected")


if __name__ == "__main__":
    main()

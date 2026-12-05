#!/usr/bin/env python3
"""Exact-rational composition: profile witness -> enstrophy -> local radius."""
from fractions import Fraction
from math import isqrt


def q(value, name):
    if isinstance(value, (bool, float)):
        raise ValueError(f"{name}: floats and booleans are forbidden")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{name}: invalid rational") from exc


def ceil_fraction(value):
    if value < 0:
        raise ValueError("ceil_fraction expects nonnegative input")
    return (value.numerator + value.denominator - 1) // value.denominator


def dyadic_sqrt_lower(value, bits=64):
    if value < 0 or isinstance(bits, bool) or not isinstance(bits, int) or bits < 1:
        raise ValueError("invalid square-root input")
    scaled = (value.numerator << (2 * bits)) // value.denominator
    return Fraction(isqrt(scaled), 1 << bits)


def certify_local_enstrophy(a, L, sobolev, period, omega_tail, tail_radius, bits=64):
    a = q(a, "a")
    L = q(L, "L")
    sobolev = q(sobolev, "sobolev")
    period = q(period, "period")
    omega_tail = q(omega_tail, "omega_tail")
    tail_radius = q(tail_radius, "tail_radius")
    if min(a, L, sobolev, period, tail_radius) <= 0 or omega_tail < 0:
        raise ValueError("witness, gradient, Sobolev, period and tail radius must be positive; tail may be zero")
    B0 = Fraction(3) * a**3 / (16 * L * sobolev**2 * (1 + 2 * L * period))
    required = Fraction(176, 7) * omega_tail**2 / B0
    radius = max(ceil_fraction(tail_radius), ceil_fraction(required))
    gradient_lower = dyadic_sqrt_lower(B0 / 4, bits)
    return {
        "enstrophy_lower": B0,
        "tail_radius_required": required,
        "integer_radius": radius,
        "gradient_L2_lower": gradient_lower,
        "inputs_independently_validated": False,
    }


def main():
    result = certify_local_enstrophy("1", "1", "1", "1", "1", "1", bits=32)
    assert result["enstrophy_lower"] == Fraction(1, 16)
    assert result["tail_radius_required"] == Fraction(2816, 7)
    assert result["integer_radius"] == 403
    assert result["gradient_L2_lower"] == Fraction(1, 8)
    print("PASS: witness-to-enstrophy lower bound")
    print("PASS: rational tail radius and integer ceiling")
    print("PASS: downward dyadic square-root enclosure")
    print("PASS: sample result", {k: str(v) for k, v in result.items()})
    for bad in (("0", "1", "1", "1", "1", "1"),
                ("1", "0", "1", "1", "1", "1"),
                ("1", "1", "0", "1", "1", "1"),
                ("1", "1", "1", "0", "1", "1"),
                ("1", "1", "1", "1", "-1", "1"),
                ("1", "1", "1", "1", "1", "0"),
                (1.0, "1", "1", "1", "1", "1")):
        try:
            certify_local_enstrophy(*bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid inputs accepted: {bad!r}")
    print("PASS: invalid inputs rejected")


if __name__ == "__main__":
    main()

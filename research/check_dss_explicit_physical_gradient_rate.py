#!/usr/bin/env python3
"""Exact-rational enclosures for the conditional DSS physical gradient rate."""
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
    if value < 0 or bits < 1:
        raise ValueError("invalid lower square-root input")
    n = (value.numerator << (2 * bits)) // value.denominator
    return Fraction(isqrt(n), 1 << bits)


def sqrt_upper(value, bits):
    if value < 0 or bits < 1:
        raise ValueError("invalid upper square-root input")
    scale = 1 << (2 * bits)
    n = (value.numerator * scale) // value.denominator
    k = isqrt(n)
    if Fraction(k * k, scale) < value:
        k += 1
    return Fraction(k, 1 << bits)


def rate_bounds(a, L, P, bits=64):
    a, L, P = q(a, "a"), q(L, "L"), q(P, "P")
    if min(a, L, P) <= 0:
        raise ValueError("a, L and P must be positive")
    lower_sq = Fraction(3) * a**3 / (256 * L * (1 + 2 * L * P))
    upper_sq = Fraction(88, 21) * L**2
    if lower_sq > upper_sq:
        raise ValueError("inconsistent profile bounds: lower rate exceeds upper rate")
    return {
        "lower_rate_dyadic": sqrt_lower(lower_sq, bits),
        "upper_rate_dyadic": sqrt_upper(upper_sq, bits),
        "lower_rate_squared": lower_sq,
        "upper_rate_squared": upper_sq,
        "inputs_independently_validated": False,
    }


def main():
    out = rate_bounds("1", "1", "1", bits=32)
    assert out["lower_rate_squared"] == Fraction(1, 256)
    assert out["lower_rate_dyadic"] == Fraction(1, 16)
    assert out["upper_rate_squared"] == Fraction(88, 21)
    assert out["lower_rate_dyadic"] ** 2 <= out["lower_rate_squared"]
    assert out["upper_rate_dyadic"] ** 2 >= out["upper_rate_squared"]
    print("PASS: lower profile-rate enclosure")
    print("PASS: upper profile-rate enclosure")
    print("PASS: lower/upper consistency")
    print("PASS:", {k: str(v) for k, v in out.items()})
    for bad in (("0", "1", "1"), ("1", "0", "1"), ("1", "1", "0"),
                (1.0, "1", "1")):
        try:
            rate_bounds(*bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid inputs accepted: {bad!r}")
    print("PASS: invalid input rejection")


if __name__ == "__main__":
    main()

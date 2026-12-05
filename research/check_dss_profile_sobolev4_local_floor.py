#!/usr/bin/env python3
"""Exact-rational DSS witness -> enstrophy -> local gradient bound, using C_S=4."""
from fractions import Fraction
from math import isqrt


def q(value, label):
    if isinstance(value, (bool, float)):
        raise ValueError(f"{label}: float/bool is not an exact proof input")
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{label}: invalid rational") from exc


def ceil_q(value):
    if value < 0:
        raise ValueError("ceil_q expects nonnegative input")
    return (value.numerator + value.denominator - 1) // value.denominator


def sqrt_lower(value, bits=64):
    if value < 0 or isinstance(bits, bool) or not isinstance(bits, int) or bits < 1:
        raise ValueError("invalid dyadic square-root input")
    n = (value.numerator << (2 * bits)) // value.denominator
    return Fraction(isqrt(n), 1 << bits)


def verify(a, L, P, C_omega, R0, bits=64):
    a, L, P, C_omega, R0 = (
        q(a, "a"), q(L, "L"), q(P, "P"),
        q(C_omega, "C_omega"), q(R0, "R0")
    )
    if min(a, L, P, R0) <= 0 or C_omega < 0:
        raise ValueError("a, L, P and R0 must be positive; C_omega nonnegative")
    B0 = Fraction(3) * a**3 / (256 * L * (1 + 2 * L * P))
    tail_radius = Fraction(176, 7) * C_omega**2 / B0
    radius = max(ceil_q(R0), ceil_q(tail_radius))
    grad_lower = sqrt_lower(B0 / 4, bits)
    return {
        "enstrophy_lower": B0,
        "tail_radius_required": tail_radius,
        "integer_radius": radius,
        "gradient_L2_lower_dyadic": grad_lower,
        "sobolev_constant_used": 4,
        "inputs_independently_validated": False,
    }


def main():
    out = verify("1", "1", "1", "1", "1", bits=32)
    assert out["enstrophy_lower"] == Fraction(1, 256)
    assert out["tail_radius_required"] == Fraction(45056, 7)
    assert out["integer_radius"] == 6437
    assert out["gradient_L2_lower_dyadic"] == Fraction(1, 32)
    print("PASS: explicit Sobolev-four enstrophy floor")
    print("PASS: exact tail radius and integer ceiling")
    print("PASS: downward dyadic local-gradient lower bound")
    print("PASS:", {k: str(v) for k, v in out.items()})
    for bad in (("0", "1", "1", "1", "1"),
                ("1", "0", "1", "1", "1"),
                ("1", "1", "0", "1", "1"),
                ("1", "1", "1", "-1", "1"),
                ("1", "1", "1", "1", "0"),
                (1.0, "1", "1", "1", "1")):
        try:
            verify(*bad)
        except ValueError:
            continue
        raise AssertionError(f"invalid input accepted: {bad!r}")
    print("PASS: invalid input rejection")


if __name__ == "__main__":
    main()

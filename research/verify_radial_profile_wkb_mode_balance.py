#!/usr/bin/env python3
"""Exact-rational checks for formal far-field WKB coefficient balances.

This checks dominant-balance algebra only. It does not prove asymptotic
solutions, an exponential dichotomy, or existence of a global profile.
"""
from fractions import Fraction

Q = Fraction


def mode_data(lam: Fraction, s: Fraction, h: Fraction) -> dict:
    lam, s, h = Q(lam), Q(s), Q(h)
    if lam <= 0 or s <= 0 or h <= 0:
        raise ValueError("lambda, s, and h must be positive rationals")

    p = Q(2) + Q(5) / (lam * h)
    b = Q(2) * p * (p - 1) * (lam * h - 1) / (3 * s * lam)
    c2 = 3 * s / (2 * h)
    alpha = -Q(3, 4) + 1 / (lam * h)
    fast_rate = lam * s / 2
    beta = -1 + 3 / (lam * h)

    a0 = 12 * lam / h + 30 / (h * h)
    a1 = 6 * lam / h
    algebraic_leading = a0 - a1 * p
    algebraic_next = (
        3 * b * h**2 * lam**3 * s
        - 4 * h**3 * lam**3
        - 26 * h**2 * lam**2
        - 20 * h * lam
        + 50
    )

    stretched_sqrt = -4 * lam * c2 / s + 6 * lam / h
    stretched_constant = (
        a0
        - 24 * c2 / (h * s)
        - 14 * c2 * lam / s
        + 8 * c2**2 / s**2
        + 6 * alpha * lam / h
        - 12 * alpha * c2 * lam / s
    )

    fast_x2 = 8 * fast_rate**4 / s**2 - 4 * fast_rate**3 * lam / s
    fast_x = (
        32 * fast_rate**3 * beta / s**2
        + 48 * fast_rate**3 / s**2
        - 12 * fast_rate**2 * beta * lam / s
        - 20 * fast_rate**2 * lam / s
        - 24 * fast_rate**2 / (h * s)
        + 6 * fast_rate * lam / h
    )

    residuals = {
        "algebraic_leading": algebraic_leading,
        "algebraic_next": algebraic_next,
        "stretched_sqrt": stretched_sqrt,
        "stretched_constant": stretched_constant,
        "fast_x2": fast_x2,
        "fast_x": fast_x,
    }
    return {
        "p": p,
        "b": b,
        "c_squared": c2,
        "stretched_power": alpha,
        "fast_rate": fast_rate,
        "fast_power": beta,
        "residuals": residuals,
    }


def verify(lam: Fraction, s: Fraction, h: Fraction) -> bool:
    data = mode_data(lam, s, h)
    return all(value == 0 for value in data["residuals"].values())


def main() -> None:
    samples = (
        (Q(1), Q(4), Q(4)),
        (Q(2), Q(3), Q(5)),
        (Q(1, 2), Q(7, 3), Q(4, 5)),
        (Q(3, 2), Q(2, 7), Q(5, 3)),
    )
    for params in samples:
        data = mode_data(*params)
        if not all(value == 0 for value in data["residuals"].values()):
            raise SystemExit(f"FAIL for {params}: {data['residuals']}")
    print(
        f"PASS: {len(samples)} exact-rational parameter triples; "
        "six algebraic/WKB coefficient residuals vanish in every case."
    )


if __name__ == "__main__":
    main()

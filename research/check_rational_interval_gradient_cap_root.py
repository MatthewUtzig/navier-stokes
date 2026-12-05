#!/usr/bin/env python3
"""Exact-rational interval enclosure and root bracket for alpha(c,Q)."""
from fractions import Fraction
from math import isqrt


def sqrt_fraction_bounds(x: Fraction, bits: int) -> tuple[Fraction, Fraction]:
    if x < 0:
        raise ValueError("square-root argument must be nonnegative")
    if bits < 1:
        raise ValueError("bits must be positive")
    scale = 1 << bits
    scaled_num = x.numerator * scale * scale
    k = isqrt(scaled_num // x.denominator)
    lo = Fraction(k, scale)
    if k * k * x.denominator == scaled_num:
        return lo, lo
    return lo, Fraction(k + 1, scale)


def alpha_interval(c: Fraction, q: Fraction, bits: int = 256
                   ) -> tuple[Fraction, Fraction]:
    if c <= 0:
        raise ValueError("c must be positive")
    cutoff = Fraction(3, 2) * c * c
    if q <= cutoff:
        return Fraction(0), Fraction(0)

    d_lo, d_hi = sqrt_fraction_bounds(9 * c * c + 48 * q, bits)
    gap = 2 * q - 3 * c * c
    factor = 2 * gap ** 3 / (q * q)

    # For D>0, (D+3c)/(D+9c)^3 is strictly decreasing in D.
    def value(d: Fraction) -> Fraction:
        return factor * (d + 3 * c) / (d + 9 * c) ** 3

    return value(d_hi), value(d_lo)


def certified_root_bracket(c: Fraction, rho: Fraction,
                           tolerance: Fraction = Fraction(1, 10**24),
                           bits: int = 256
                           ) -> tuple[Fraction, Fraction] | None:
    """Bracket the unique root alpha(c,Q)=rho using exact rational bounds.

    Returns None when rho>=1/3, because alpha(c,Q)<1/3 for every finite Q.
    """
    if c <= 0 or rho <= 0 or tolerance <= 0:
        raise ValueError("c, rho and tolerance must be positive")
    if rho >= Fraction(1, 3):
        return None

    lo = Fraction(3, 2) * c * c
    hi = max(3 * c * c, Fraction(1))
    while alpha_interval(c, hi, bits)[0] <= rho:
        hi *= 2

    for _ in range(512):
        if hi - lo <= tolerance:
            break
        mid = (lo + hi) / 2
        separated = False
        current_bits = bits
        for _ in range(5):
            a_lo, a_hi = alpha_interval(c, mid, current_bits)
            if a_hi < rho:
                lo = mid
                separated = True
                break
            if a_lo > rho:
                hi = mid
                separated = True
                break
            current_bits *= 2
        if not separated:
            # The exact root may coincide with this rational midpoint;
            # the existing bracket remains rigorous and is returned.
            break

    assert alpha_interval(c, lo, bits)[1] < rho
    assert alpha_interval(c, hi, bits)[0] > rho
    return lo, hi


def main() -> None:
    c = Fraction(1, 4)
    assert certified_root_bracket(c, Fraction(1, 3)) is None
    assert certified_root_bracket(c, Fraction(2, 5)) is None

    for rho in (Fraction(1, 1000), Fraction(1, 100),
                Fraction(1, 10), Fraction(1, 5), Fraction(3, 10)):
        lo, hi = certified_root_bracket(c, rho)
        assert lo < hi
        assert hi - lo <= Fraction(1, 10**24)
        assert alpha_interval(c, lo)[1] < rho
        assert alpha_interval(c, hi)[0] > rho

    print("PASS: exact rational square-root enclosures, outward alpha bounds, "
          "certified monotone root brackets, and rho>=1/3 branch")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Reproduce the interval equality/nonzero defect in the public verifier.

This is a minimal exact-rational model of the published Iv comparison methods;
it deliberately does not import python-flint.
"""
from fractions import Fraction as F


class FloatEqualityInterval:
    def __init__(self, lo: F, hi: F | None = None):
        self.lo = F(lo)
        self.hi = F(lo if hi is None else hi)
        if self.lo > self.hi:
            raise ValueError("invalid interval")

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, FloatEqualityInterval):
            other = FloatEqualityInterval(F(other))
        return float(self.lo) == float(other.lo) and float(self.hi) == float(other.hi)

    def __ne__(self, other: object) -> bool:
        return not self.__eq__(other)

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, FloatEqualityInterval):
            other = FloatEqualityInterval(F(other))
        return self.hi < other.lo

    def __gt__(self, other: object) -> bool:
        if not isinstance(other, FloatEqualityInterval):
            other = FloatEqualityInterval(F(other))
        return self.lo > other.hi


def rigorous_nonzero(interval: FloatEqualityInterval) -> bool:
    zero = FloatEqualityInterval(F(0))
    return interval > zero or interval < zero


class RationalBall:
    """Exact-rational model of an Arb ball with strict-separation ordering."""
    def __init__(self, lo: F, hi: F | None = None):
        self.lo = F(lo)
        self.hi = F(lo if hi is None else hi)
        if self.lo > self.hi:
            raise ValueError("invalid ball")

    def __lt__(self, other: "RationalBall") -> bool:
        return self.hi < other.lo

    def __gt__(self, other: "RationalBall") -> bool:
        return self.lo > other.hi

    def __mul__(self, other: "RationalBall") -> "RationalBall":
        products = (
            self.lo * other.lo, self.lo * other.hi,
            self.hi * other.lo, self.hi * other.hi,
        )
        return RationalBall(min(products), max(products))


class MinMaxInterval:
    """Mirror Iv.__mul__: min/max over four interval-valued endpoint products."""
    def __init__(self, lo: RationalBall, hi: RationalBall):
        self.lo = lo
        self.hi = hi

    def __mul__(self, other: "MinMaxInterval") -> "MinMaxInterval":
        candidates = (
            self.lo * other.lo, self.lo * other.hi,
            self.hi * other.lo, self.hi * other.hi,
        )
        return MinMaxInterval(min(candidates), max(candidates))


def test_min_max_can_under_enclose_overlapping_product_balls() -> None:
    # Both input intervals have rigorously ordered endpoint balls.
    x = MinMaxInterval(
        RationalBall(F(1), F(101, 100)),
        RationalBall(F(102, 100), F(103, 100)),
    )
    y = MinMaxInterval(
        RationalBall(F(-103, 100), F(-102, 100)),
        RationalBall(F(-101, 100), F(-1)),
    )
    assert x.lo.hi < x.hi.lo
    assert y.lo.hi < y.hi.lo

    # The exact product hull is [-1.0609, -1.0]. The verifier's Python
    # max() sees overlapping candidates and silently keeps the first one.
    result = x * y
    assert result.lo.lo == F(-10609, 10000)
    assert result.hi.hi == F(-102, 100)
    assert result.hi.hi < F(-1)


def main() -> None:
    zero = FloatEqualityInterval(F(0))
    crossing = FloatEqualityInterval(F(-1), F(1))

    # Current verifier logic: __ne__ is simply not __eq__.
    assert crossing != zero
    # Correct interval logic: neither endpoint separates the interval from zero.
    assert not (crossing > zero or crossing < zero)
    assert not rigorous_nonzero(crossing)

    positive = FloatEqualityInterval(F(1, 2), F(3, 4))
    negative = FloatEqualityInterval(F(-3, 4), F(-1, 2))
    assert rigorous_nonzero(positive)
    assert rigorous_nonzero(negative)

    # Distinct exact values alias after binary64 conversion.
    one = FloatEqualityInterval(F(1))
    near_one = FloatEqualityInterval(F(1) + F(1, 2**100))
    assert one.lo != near_one.lo
    assert float(one.lo) == float(near_one.lo)
    # The published float-based equality therefore returns a false positive.
    assert one == near_one

    test_min_max_can_under_enclose_overlapping_product_balls()

    print("PASS: reproduced zero-crossing false acceptance and binary64 equality alias")
    print("PASS: reproduced min/max under-enclosure for overlapping product balls")
    print("AUDIT: current Iv.__ne__ is not a valid interval nonzero test")


if __name__ == "__main__":
    main()

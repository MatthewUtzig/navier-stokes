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

    print("PASS: reproduced zero-crossing false acceptance and binary64 equality alias")
    print("AUDIT: current Iv.__ne__ is not a valid interval nonzero test")


if __name__ == "__main__":
    main()

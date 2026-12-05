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

    # Boundary-touching intervals also contain zero and must fail the
    # nonzero proof obligation. The legacy != predicate accepts both.
    touches_from_right = FloatEqualityInterval(F(0), F(1))
    touches_from_left = FloatEqualityInterval(F(-1), F(0))
    assert touches_from_right != zero
    assert touches_from_left != zero
    assert not rigorous_nonzero(touches_from_right)
    assert not rigorous_nonzero(touches_from_left)
    assert not rigorous_nonzero(zero)

    positive = FloatEqualityInterval(F(1, 2), F(3, 4))
    negative = FloatEqualityInterval(F(-3, 4), F(-1, 2))
    assert rigorous_nonzero(positive)
    assert rigorous_nonzero(negative)

    # Exhaust every closed interval whose endpoints lie on a quarter-grid
    # in [-2, 2]. Strict separation is equivalent to excluding zero.
    grid = [F(k, 4) for k in range(-8, 9)]
    total = contains_zero = legacy_false_accepts = 0
    for lo in grid:
        for hi in grid:
            if lo > hi:
                continue
            interval = FloatEqualityInterval(lo, hi)
            expected_nonzero = hi < 0 or lo > 0
            assert rigorous_nonzero(interval) == expected_nonzero
            total += 1
            if lo <= 0 <= hi:
                contains_zero += 1
                if interval != zero:
                    legacy_false_accepts += 1
                assert not rigorous_nonzero(interval)
    assert (total, contains_zero, legacy_false_accepts) == (153, 81, 80)

    # Distinct exact values alias after binary64 conversion.
    one = FloatEqualityInterval(F(1))
    near_one = FloatEqualityInterval(F(1) + F(1, 2**100))
    assert one.lo != near_one.lo
    assert float(one.lo) == float(near_one.lo)
    # The published float-based equality therefore returns a false positive.
    assert one == near_one

    print("PASS: 153 exact-rational intervals; strict zero exclusion is correct")
    print("PASS: legacy != 0 falsely accepts 80 of 81 intervals containing zero")
    print("PASS: reproduced binary64 alias of distinct exact endpoints")
    print("AUDIT: current Iv.__ne__ is not a valid interval nonzero test")


if __name__ == "__main__":
    main()

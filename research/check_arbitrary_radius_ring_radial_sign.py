#!/usr/bin/env python3
"""Exact-rational checks of the arbitrary-radius ring-kernel sign lemma."""
from fractions import Fraction as F


def check(rt: F, rs: F, h: F) -> None:
    assert rt > 0 and rs > 0 and h != 0
    a = rt * rt + rs * rs + h * h
    b = 2 * rt * rs
    assert a > b > 0  # strict positivity of every angular denominator
    # At rational cosine c in (0,1), the paired integrand is positive:
    # c[(a-bc)^(-3/2) - (a+bc)^(-3/2)] > 0.
    # Compare positive denominators exactly; s -> s^(-3/2) is decreasing.
    for c in (F(1, 100), F(1, 4), F(1, 2), F(3, 4), F(99, 100)):
        left, right = a - b * c, a + b * c
        assert left > 0
        assert right > left
        assert c > 0


def main() -> None:
    cases = [
        (F(1), F(1), F(2)),
        (F(1, 3), F(7, 5), F(2, 3)),
        (F(5, 2), F(1, 4), F(-3, 7)),
        (F(9, 4), F(2, 3), F(5, 6)),
        (F(1), F(3), F(-2)),
    ]
    for case in cases:
        check(*case)
    print(f"PASS: exact denominator ordering for {len(cases)} unequal/equal-radius geometries")
    print("PASS: paired-integrand positivity follows for every cosine in (0,1)")
    print("LIMIT: exact sign lemma concerns thin-filament mutual radial velocity only")


if __name__ == "__main__":
    main()

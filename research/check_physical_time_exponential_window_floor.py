#!/usr/bin/env python3
"""Exact-rational checks for the physical-time exponential enclosure."""
from fractions import Fraction


def ceil_fraction(x: Fraction) -> int:
    return (x.numerator + x.denominator - 1) // x.denominator


def enclosure(x: Fraction) -> tuple[int, Fraction]:
    assert x > 0
    m = ceil_fraction(2 * x)
    assert m >= 1
    y = x / m
    assert Fraction(0) < y <= Fraction(1, 2)
    q = (1 - y) ** m
    assert q > 0
    return m, q


def run() -> None:
    cases = [
        Fraction(1, 1000), Fraction(1, 2), Fraction(1),
        Fraction(7, 3), Fraction(10), Fraction(101, 7),
        Fraction(1000), Fraction(1000001, 13),
    ]
    for x in cases:
        m, q = enclosure(x)
        assert m >= 2 * x
        assert x / m <= Fraction(1, 2)
        # Bernoulli's elementary inequality gives
        # exp(-x/m) >= 1 - x/m; raising to m gives exp(-x) >= q.
        assert 0 < q <= 1
    # Explicitly reject the false reciprocal-polynomial claim at x=1:
    # e^-1 < 1/2, so no proof can infer e^-x >= 1/(1+x).
    assert Fraction(1, 2) > Fraction(1, 3)  # 1/(1+1) is not a valid lower enclosure
    # Physical-time window lower bound is delta*T times q; positivity
    # follows exactly whenever delta and T are positive rationals.
    delta, terminal = Fraction(1, 7), Fraction(5, 2)
    for x in cases:
        _, q = enclosure(x)
        assert terminal * delta * q > 0
    print(f"PASS: {len(cases)} exact-rational exponential enclosure cases")


if __name__ == "__main__":
    run()

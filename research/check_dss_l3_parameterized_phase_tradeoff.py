#!/usr/bin/env python3
"""Exact-rational checks for the parameterized DSS phase-set tradeoff."""
from fractions import Fraction as F


def phase_tradeoff(K: F, P: F, upper: F, theta: F):
    if min(K, P, upper) <= 0 or not 0 < theta < 1:
        raise ValueError("K, P, upper positive and 0 < theta < 1 required")
    if K > P * upper:
        raise ValueError("inconsistent mean and pointwise bounds")
    phase_measure = (1 - theta) * K / upper
    threshold_coefficient = theta * K / P
    product_coefficient = phase_measure * threshold_coefficient
    return phase_measure, threshold_coefficient, product_coefficient


def main():
    cases = 0
    for K, P, upper in (
        (F(1, 10), F(2), F(1, 4)),
        (F(1, 3), F(5), F(1, 2)),
        (F(7, 10), F(2), F(1)),
        (F(3, 2), F(4), F(1)),
    ):
        for theta in (F(1, 10), F(1, 4), F(1, 2), F(3, 4), F(9, 10)):
            measure, amplitude, product = phase_tradeoff(K, P, upper, theta)
            assert measure > 0 and amplitude > 0 and product > 0
            assert measure <= F(3, 4) * P
            # Exact quadratic optimum at theta=1/2.
            balanced = phase_tradeoff(K, P, upper, F(1, 2))[2]
            assert product <= balanced
            if theta == F(1, 2):
                assert product == balanced
            cases += 1

    K, P, upper = F(1, 3), F(5), F(1, 2)
    m25, a25, p25 = phase_tradeoff(K, P, upper, F(1, 4))
    m50, a50, p50 = phase_tradeoff(K, P, upper, F(1, 2))
    assert m50 == F(2, 3) * m25
    assert a50 == 2 * a25
    assert p50 == F(4, 3) * p25

    for bad in (F(0), F(1), F(-1), F(2)):
        try:
            phase_tradeoff(F(1), F(1), F(2), bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid theta accepted: {bad}")
    print(f"PASS: {cases} exact-rational phase tradeoff cases")
    print("PASS: theta=1/2 uniquely maximizes theta*(1-theta)")
    print("PASS: balanced choice scales phase measure by 2/3, doubles amplitude coefficient, improves product by 4/3 vs theta=1/4")
    print("NOTE: checks are algebraic bookkeeping, not a PDE profile certificate")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational checks for the vanishing-error DSS L3 transfer lemma.

This checks algebra and quantifier bookkeeping only. It does not prove the
analytic profile hypotheses, tracking convergence, or a Navier-Stokes solution.
"""
from fractions import Fraction


def ceil_fraction(x: Fraction) -> int:
    return -((-x.numerator) // x.denominator)


def main() -> None:
    # Finite-ball Holder L6 -> L3 in dimension three:
    # |B_R|^(1/3 - 1/6) = (4*pi/3)^(1/6) R^(3*(1/6)) = c R^(1/2).
    assert Fraction(1, 3) - Fraction(1, 6) == Fraction(1, 6)
    assert 3 * Fraction(1, 6) == Fraction(1, 2)

    # Critical L3 similarity scaling: amplitude tau^-1/2,
    # spatial Jacobian tau^(3/2), hence cubic integral is invariant.
    assert 3 * Fraction(-1, 2) + Fraction(3, 2) == 0

    # Choose R first so the period-averaged profile L3 cubed exceeds (2M)^3.
    samples = [
        (Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(2), Fraction(3), Fraction(5, 2)),
        (Fraction(7, 3), Fraction(5, 4), Fraction(9, 2)),
    ]
    for M, K, period in samples:
        assert M > 0 and K > 0 and period > 0
        threshold = period * (2 * M) ** 3 / K
        assert threshold > 0
        assert (K / period) * threshold == (2 * M) ** 3

    # Abstract convergence supplies S after R is fixed. Choose n so the
    # entire interval [s0+nP-delta, s0+nP+delta] lies after S.
    shifts = [
        (Fraction(1), Fraction(1, 2), Fraction(0), Fraction(1, 10)),
        (Fraction(3), Fraction(2, 3), Fraction(1, 4), Fraction(1, 12)),
        (Fraction(5, 2), Fraction(7, 4), Fraction(9, 5), Fraction(1, 5)),
    ]
    for period, phase, threshold_time, delta in shifts:
        assert period > 0 and 0 <= phase <= period
        assert 0 < delta <= period / 4
        n = max(0, ceil_fraction((threshold_time - phase + delta) / period))
        left = phase + n * period - delta
        right = phase + n * period + delta
        assert left >= threshold_time
        assert right - left == 2 * delta
        assert 2 * delta < period

    # Physical-time image J_n has length exp(-a_n)*(1-exp(-2 delta)).
    # Both factors are strictly positive whenever a_n is finite and delta>0.
    for _, _, _, delta in shifts:
        assert delta > 0
        # The exponential is positive and strictly increasing; hence
        # 1-exp(-2 delta) > 0. Numerical samples check implementation scale.
        import math
        factor = 1.0 - math.exp(-2.0 * float(delta))
        assert factor > 0.0

    # Any error envelope tending to zero can meet a fixed positive tolerance
    # after S; these examples are illustrations, not assumptions of theorem.
    envelopes = [
        lambda s: 2.0 * math.exp(-0.4 * s),
        lambda s: 3.0 / (1.0 + s) ** 0.75,
        lambda s: 1.0 / math.log(2.0 + s),
    ]
    tolerance = 1e-1
    for envelope in envelopes:
        assert envelope(1e9) < tolerance

    print("PASS: finite-ball Holder exponent, critical L3 scaling,")
    print("      radius-first averaging threshold, abstract convergence")
    print("      shift selection, disjoint bands, and positive time measure.")
    print("NOTE: analytic convergence and PDE hypotheses remain external.")


if __name__ == "__main__":
    main()

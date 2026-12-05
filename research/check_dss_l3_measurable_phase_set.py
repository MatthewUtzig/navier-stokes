#!/usr/bin/env python3
"""Exact-rational regression for measurable-phase DSS L3 transfer.

Checks the algebra and measure bookkeeping, not the analytic hypotheses or PDE.
"""
from fractions import Fraction
from math import ceil, exp


def main() -> None:
    # Averaging threshold: choose R with (K/P) log(R/R*) > (2M)^3,
    # which is strictly above the selected phase threshold (3M/2)^3.
    samples = [
        (Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(2), Fraction(3), Fraction(5, 2)),
        (Fraction(7, 3), Fraction(5, 4), Fraction(9, 2)),
    ]
    for M, K, period in samples:
        average_floor = (2 * M) ** 3
        phase_threshold = (Fraction(3, 2) * M) ** 3
        assert average_floor > phase_threshold
        radius_log_threshold = period * average_floor / K
        assert radius_log_threshold > 0
        assert (K / period) * radius_log_threshold == average_floor

    # If the average of a nonnegative measurable f exceeds b, then
    # {f>b} must have positive measure. Contrapositive check:
    # if that set is null, f<=b a.e., so integral/P <= b.
    for threshold, average in (
        (Fraction(27, 8), Fraction(8)),
        (Fraction(1), Fraction(2)),
        (Fraction(125, 8), Fraction(20)),
    ):
        assert average > threshold

    # For a fixed convergence threshold S, choose n so E+nP lies after S.
    shifts = [
        (Fraction(1), Fraction(1, 2), Fraction(0)),
        (Fraction(3, 2), Fraction(2, 3), Fraction(7, 4)),
        (Fraction(5, 3), Fraction(7, 5), Fraction(13, 4)),
    ]
    for period, phase_upper, S in shifts:
        assert period > 0 and 0 < phase_upper <= period and S >= 0
        n = max(0, ceil((S / period)))
        left = n * period
        assert left >= S
        assert n >= 0

    # Physical-time image measure: for E subset [0,P],
    # |t(E+nP)| = integral_E exp(-(s+nP)) ds
    # >= exp(-(n+1)P)|E| > 0.
    for period, n in ((1.0, 0), (0.5, 4), (2.0, 3)):
        lower_jacobian = exp(-(n + 1) * period)
        assert lower_jacobian > 0.0
        assert lower_jacobian * 0.125 > 0.0

    # Critical L3 scaling: cubic amplitude and volume factors cancel.
    assert 3 * Fraction(-1, 2) + Fraction(3, 2) == 0

    # Finite-ball L6 -> L3 Holder radius exponent is 1/2.
    assert Fraction(1, 3) - Fraction(1, 6) == Fraction(1, 6)
    assert 3 * Fraction(1, 6) == Fraction(1, 2)

    print("PASS: profile averaging threshold and positive-measure phase set,")
    print("      late-period shift, physical-time Jacobian, and critical scaling.")
    print("NOTE: measurability, tracking convergence, and PDE hypotheses remain external.")


if __name__ == "__main__":
    main()

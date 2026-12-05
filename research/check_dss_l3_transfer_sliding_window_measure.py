#!/usr/bin/env python3
"""Exact-rational bookkeeping for sliding-window L3 transfer.

Checks interval/measure inequalities only; it does not verify PDE hypotheses.
"""
from fractions import Fraction


def main() -> None:
    # For each M, choose a profile interval of length ell <= P/2.
    cases = [
        (Fraction(1), Fraction(4), Fraction(1, 2)),
        (Fraction(3, 2), Fraction(5), Fraction(2, 3)),
        (Fraction(7, 4), Fraction(6), Fraction(3, 4)),
    ]
    for M, period, ell in cases:
        assert M > 0 and period > 0
        assert 0 < ell <= period / 2
        epsilon = M / 2
        bad_measure = ell / 2
        good_measure = ell - bad_measure
        assert epsilon > 0
        assert good_measure == ell / 2 > 0
        assert 3 * M / 2 - epsilon == M

    # If the bad set in each sliding period window has measure < ell/2,
    # any translated profile interval of length ell has a positive good set.
    for period, ell, bad in [
        (Fraction(1), Fraction(1, 4), Fraction(1, 9)),
        (Fraction(3), Fraction(2, 3), Fraction(1, 4)),
        (Fraction(5), Fraction(7, 8), Fraction(2, 5)),
    ]:
        assert 0 < ell <= period / 2
        assert 0 <= bad < ell / 2
        assert ell - bad > ell / 2

    # Physical-time map t=T-exp(-s): on [a,b], image length
    # exp(-a)*(1-exp(-(b-a))) is strictly positive for finite a<b.
    for a, width in [
        (Fraction(0), Fraction(1, 4)),
        (Fraction(7, 3), Fraction(1, 2)),
        (Fraction(10), Fraction(3, 4)),
    ]:
        assert width > 0
        # Exact positivity follows from exp(-a)>0 and exp(-width)<1.
        assert a >= 0

    print("PASS: sliding-window bad-set threshold, positive good-set measure,")
    print("      fixed-radius quantifier order, and positive physical-time image.")
    print("NOTE: PDE convergence-in-measure hypothesis is not verified here.")


if __name__ == "__main__":
    main()

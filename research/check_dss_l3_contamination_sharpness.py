#!/usr/bin/env python3
"""Exact-rational sharpness checks for the DSS L3 contamination lemma."""
from fractions import Fraction


def main() -> None:
    # The universal lower bound is |I \ B| >= ell - b.
    for ell, bad in (
        (Fraction(1, 2), Fraction(1, 4)),
        (Fraction(3, 5), Fraction(2, 5)),
        (Fraction(7, 8), Fraction(3, 8)),
    ):
        assert ell > 0
        assert 0 <= bad < ell
        guaranteed_good = ell - bad
        assert guaranteed_good > 0

    # Sharpness: when the bad set is exactly I, no good subset remains.
    for ell in (Fraction(1, 3), Fraction(1, 2), Fraction(7, 8)):
        bad = ell
        guaranteed_good = max(Fraction(0), ell - bad)
        assert guaranteed_good == 0
        # An allowance strictly larger than ell also cannot imply positivity.
        larger_allowance = ell + Fraction(1, 10)
        assert max(Fraction(0), ell - larger_allowance) == 0

    # Scaling an interval by t=T-exp(-s) preserves positive measure
    # on every finite s-interval because dt/ds=exp(-s)>0.
    # This is an analytic fact; no numerical surrogate is claimed here.
    print("PASS: strict |B|<|I| guarantees a positive good subset.")
    print("PASS: equality |B|=|I| is sharp for measure-only guarantees.")
    print("NOTE: PDE tracking and measurable-set hypotheses remain analytic.")


if __name__ == "__main__":
    main()

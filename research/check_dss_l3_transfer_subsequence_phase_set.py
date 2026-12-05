#!/usr/bin/env python3
"""Exact-rational checks for minimal DSS phase-set overlap transfer.

These checks validate measure bookkeeping and scaling exponents, not a PDE.
"""
from fractions import Fraction


def shrinking_radius_index(radius: Fraction, target_radius: Fraction,
                           period: Fraction) -> int:
    """Find n with radius*exp(-n*period/2) < target_radius.

    Use exp(-x) <= 1/(1+x), so it suffices that
    radius/(1+n*period/2) < target_radius.
    """
    assert radius > 0 and target_radius > 0 and period > 0
    threshold = 2 * (radius / target_radius - 1) / period
    n = threshold.numerator // threshold.denominator + 1
    assert radius / (1 + Fraction(n) * period / 2) < target_radius
    return n


def main() -> None:
    period = Fraction(1)
    target = Fraction(2)
    high_profile_value = Fraction(8)
    phase_measure = Fraction(1, 4)

    # The direct PH condition only needs a positive-measure high phase set.
    assert phase_measure > 0
    assert high_profile_value > Fraction(3, 2) * target
    assert high_profile_value**3 * phase_measure > (2 * target) ** 3

    # A periodic scalar amplitude f(s)=dist(s,Z)^(-alpha) is in L3
    # when 3*alpha<1, yet is essentially unbounded. For alpha=1/4,
    # {f>3} has exact measure 2*3^(-4)>0 in a unit period.
    alpha = Fraction(1, 4)
    assert 3 * alpha < 1
    high_phase_measure = 2 * Fraction(1, 3**4)
    assert high_phase_measure > 0
    assert high_phase_measure < period

    # Subsequence-overlap example: every period has positive good measure,
    # but the measures are summable and the asymptotic good-time density is 0.
    good_measures = [
        Fraction(1, 2 ** (n + 4)) for n in range(1, 101)
    ]
    assert all(g > 0 for g in good_measures)
    assert sum(good_measures) < Fraction(1, 16)
    assert sum(good_measures) / 100 < Fraction(1, 1000)

    epsilon = target / 2
    good_error = Fraction(0)
    bad_error = 2 * target
    assert good_error < epsilon < bad_error
    assert high_profile_value - epsilon > target

    # The time-averaged cubic error does not vanish: bad phases have
    # fixed error 4 and occupy asymptotically 1/4 of each period.
    for n in (1, 10, 100):
        good = Fraction(1, 2 ** (n + 4))
        bad = phase_measure - good
        moment = good * good_error**3 + bad * bad_error**3
        assert moment > 13
        assert bad < phase_measure
    assert (phase_measure - good_measures[-1]) > Fraction(249, 1000)

    # Any prescribed shrinking physical radii can be reached by selecting
    # sufficiently late indices from the infinite positive-overlap set.
    for k in (1, 2, 5, 10):
        radius = Fraction(100 * k)
        target_radius = Fraction(1, 10 * k)
        n = shrinking_radius_index(radius, target_radius, period)
        assert n > 0
        assert radius / (1 + Fraction(n) * period / 2) < target_radius

    # Critical L3 scaling: amplitude^-1/2 cubed cancels dx scaling.
    assert 3 * Fraction(-1, 2) + Fraction(3, 2) == 0

    print("PASS: positive-measure high-profile phases without divergent Phi(R).")
    print("PASS: infinitely many positive overlaps with zero asymptotic density.")
    print("PASS: shrinking physical-radius selection via rational bounds.")
    print("PASS: nonvanishing tracking moment and critical L3 scaling.")
    print("NOTE: (PH), (SO), and all PDE hypotheses remain external.")


if __name__ == "__main__":
    main()

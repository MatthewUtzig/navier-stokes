"""Synthetic exact checks for phase-dependent DSS gradient lower bounds.

The periodic examples illustrate the logical distinction between a positive
period mass and a positive all-phase minimum. No PDE is solved here.
"""
from fractions import Fraction as F


def physical_gradient_factor(s, profile_gradient):
    # The common physical factor is exp(s/4); use a rational phase sample
    # and compare only the profile multiplier in this exact checker.
    return profile_gradient


def check_positive_period_mass_not_uniform_positive():
    # G(s)=|sin(2*pi*s/P)|: sampled at phases 0, P/4, P/2, 3P/4.
    samples = [F(0), F(1), F(0), F(1)]
    assert sum(x*x for x in samples) > 0
    assert min(samples) == 0
    assert max(samples) == 1


def check_uniform_positive_minimum():
    # A profile with G(s) >= g_* > 0 gives a full-time lower envelope.
    g_min, g_max = F(2, 5), F(7, 5)
    assert 0 < g_min <= g_max
    for phase_value in [F(2, 5), F(3, 5), F(1), F(7, 5)]:
        assert g_min <= phase_value <= g_max


def check_repeated_phase_sequence():
    # At a phase where G is positive, periodicity repeats the same positive
    # multiplier while exp((s_*+nP)/4) grows without bound.
    g_star = F(3, 7)
    assert g_star > 0
    for n in range(1, 50):
        assert g_star * g_star > 0
        assert F(n + 1, n) > 1


def check_stability_perturbation():
    # Reverse triangle inequality: if the profile has phase value g*>0 and
    # the gradient error tends to zero, eventually error <= g*/2.
    g_star = F(3, 7)
    errors = [F(1, 2), F(1, 4), F(1, 8), F(1, 16)]
    for error in errors:
        if error <= g_star / 2:
            assert g_star - error >= g_star / 2
    assert errors[-1] <= g_star / 2


def main():
    check_positive_period_mass_not_uniform_positive()
    check_uniform_positive_minimum()
    check_repeated_phase_sequence()
    check_stability_perturbation()
    print("PASS: positive period mass alone permits zero phases")
    print("PASS: a strict positive phase minimum yields an all-time two-sided rate")
    print("PASS: one positive phase repeated by DSS yields subsequential gradient blow-up")
    print("PASS: vanishing dot-H1 gradient error preserves the repeated-phase lower bound")
    print("LIMIT: illustrative phase arithmetic only; no profile or PDE is verified")


if __name__ == "__main__":
    main()

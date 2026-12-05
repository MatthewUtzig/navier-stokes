#!/usr/bin/env python3
"""Exact-rational checks for pressure dipole resonance multipliers.

This checks the scalar spectral algebra only. The annular-flux lemma in the
accompanying note is the mathematical proof of the zero-mode cancellation.
"""
from fractions import Fraction as Q


def norm_sq(re: Q, im: Q) -> Q:
    return re * re + im * im


def mode_multiplier(k: Q, ell: int) -> tuple[Q, Q]:
    # alpha = -2 + i*k; alpha*(alpha+1) - ell*(ell+1)
    return (Q(2 - ell * (ell + 1)) - k * k, -3 * k)


def critical_l1_multiplier(k: Q) -> tuple[Q, Q]:
    return mode_multiplier(k, 1)


def subcritical_l1_multiplier(delta: Q, k: Q) -> tuple[Q, Q]:
    # alpha = -2 - delta + i*k
    return (
        delta * (delta + 3) - k * k,
        -(3 + 2 * delta) * k,
    )


def twisted_kappa_star(phase_turns: Q) -> Q:
    # kappa = (2*pi/L) * (n + m*phase_turns), m in {-1,0,1}.
    # The common factor 2*pi/L is omitted; this checks positivity of the
    # smallest nonzero l=1 Floquet frequency for a fixed rotation phase.
    candidates = []
    for n in range(-4, 5):
        for m in (-1, 0, 1):
            value = Q(n) + m * phase_turns
            if value:
                candidates.append(abs(value))
    return min(candidates)


def main() -> None:
    nonzero_frequencies = [Q(1, 10), Q(1, 3), Q(1), Q(3, 2), Q(4)]
    for k in nonzero_frequencies:
        re, im = critical_l1_multiplier(k)
        assert norm_sq(re, im) == k * k * (k * k + 9)
        assert norm_sq(re, im) > 0
        for ell in range(0, 10):
            re_all, im_all = mode_multiplier(k, ell)
            assert norm_sq(re_all, im_all) >= 9 * k * k
            if ell >= 2:
                assert -re_all >= 4 + k * k

    assert critical_l1_multiplier(Q(0)) == (Q(0), Q(0))
    for ell in [0, *range(2, 10)]:
        re0, im0 = mode_multiplier(Q(0), ell)
        assert im0 == 0 and abs(re0) >= 2

    deltas = [Q(1, 10), Q(1, 2), Q(1), Q(2)]
    for delta in deltas:
        re0, im0 = subcritical_l1_multiplier(delta, Q(0))
        assert re0 == delta * (delta + 3) > 0
        assert im0 == 0
        for k in nonzero_frequencies:
            re, im = subcritical_l1_multiplier(delta, k)
            assert norm_sq(re, im) > 0

    for phase in [Q(0), Q(1, 7), Q(1, 3), Q(1, 2), Q(2, 3)]:
        assert twisted_kappa_star(phase) > 0
    assert twisted_kappa_star(Q(0)) == 1
    assert twisted_kappa_star(Q(1, 2)) == Q(1, 2)

    print("PASS: critical, subcritical, and fixed-axis Floquet pressure multipliers")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational checks for the pointwise temporal enstrophy/Sobolev bound.

This checks finite-measure algebra and exponent bookkeeping only. It does not
verify the profile PDE, integrations by parts, spatial tails, or a certificate.
"""
from fractions import Fraction as F


def mean(values):
    if not values:
        raise ValueError("empty sample")
    return sum(values, F(0)) / len(values)


def instantaneous_stretching(nu, a_values, b_values, bprime_values):
    if not (len(a_values) == len(b_values) == len(bprime_values)):
        raise ValueError("incompatible time samples")
    if nu <= 0 or any(a < 0 for a in a_values) or any(b <= 0 for b in b_values):
        raise ValueError("require positive viscosity, A >= 0, and B > 0")
    return tuple(
        nu * a + b / 4 + bp / 2
        for a, b, bp in zip(a_values, b_values, bprime_values)
    )


def temporal_moment(f_values, b_values, q):
    if not F(1) <= q <= F(4):
        raise ValueError("q must lie in [1, 4]")
    if len(f_values) != len(b_values) or any(b <= 0 for b in b_values):
        raise ValueError("incompatible samples or nonpositive B")
    return mean(tuple(max(f, F(0)) ** q / b ** (q - 1)
                      for f, b in zip(f_values, b_values)))


def averaged_moment(f_values, b_values, q):
    fbar = mean(f_values)
    bbar = mean(b_values)
    if fbar <= 0:
        raise ValueError("the averaged lower bound requires mean F > 0")
    return fbar ** q / bbar ** (q - 1)


def sobolev_exponents(q):
    if not F(1) <= q <= F(4):
        raise ValueError("the Sobolev interpolation range is 1 <= q <= 4")
    r = F(12) / (6 - q)
    theta = q / 4
    x_power = 2 - q / 2
    y_power = 3 * q / 2
    assert q / 6 + 2 / r == 1
    assert 1 / r == (1 - theta) / 2 + theta / 6
    # C_S^(-3q/2) = 3^(3q/4) * pi^q / 2^q.
    return r, theta, x_power, y_power, q, 3 * q / 4


def check_temporal_jensen():
    samples = (
        # Positive but nonconstant F/B: strict Jensen gap.
        (F(1), (F(0), F(1), F(4)), (F(1), F(2), F(3)), (F(0), F(0), F(0))),
        # One negative instantaneous stretching balance, positive mean.
        (F(1), (F(0), F(4)), (F(1), F(1)), (F(-1), F(1))),
        # Constant F/B: equality for every q.
        (F(1), (F(5, 4), F(5, 2), F(5)), (F(1), F(2), F(4)),
         (F(0), F(0), F(0))),
    )
    for nu, a_values, b_values, bprime_values in samples:
        f_values = instantaneous_stretching(nu, a_values, b_values, bprime_values)
        assert mean(f_values) > 0
        for q in (F(1), F(2), F(3), F(4)):
            local = temporal_moment(f_values, b_values, q)
            averaged = averaged_moment(f_values, b_values, q)
            assert local >= averaged

    # The first sample has a strict gap for q > 1.
    nu, a_values, b_values, bprime_values = samples[0]
    f_values = instantaneous_stretching(nu, a_values, b_values, bprime_values)
    assert temporal_moment(f_values, b_values, F(2)) > averaged_moment(
        f_values, b_values, F(2)
    )

    # The second sample has F < 0 at one time, so F_+ > F strictly.
    nu, a_values, b_values, bprime_values = samples[1]
    f_values = instantaneous_stretching(nu, a_values, b_values, bprime_values)
    assert min(f_values) < 0
    assert temporal_moment(f_values, b_values, F(1)) > mean(f_values)


def check_periodic_derivative_cancels():
    # Periodicity means the integral of B' over a full period is zero.
    bprime = (F(-3, 2), F(1, 2), F(1, 3), F(2, 3))
    assert sum(bprime, F(0)) == 0


def check_finite_window_endpoint():
    nu = F(2, 3)
    a_values = (F(1), F(2), F(3), F(4))
    b_values = (F(2), F(3), F(4), F(5))
    bprime_values = (F(1, 4), F(1, 4), F(1, 4), F(1, 4))
    f_values = instantaneous_stretching(nu, a_values, b_values, bprime_values)
    length = F(4)
    b_start, b_end = F(1), F(2)
    endpoint_mean = (b_end - b_start) / (2 * length)
    expected = nu * mean(a_values) + mean(b_values) / 4 + endpoint_mean
    assert mean(f_values) == expected
    assert expected > 0
    for q in (F(1), F(2), F(3), F(4)):
        assert temporal_moment(f_values, b_values, q) >= (
            expected ** q / mean(b_values) ** (q - 1)
        )


def check_sobolev_exponents():
    expected = {
        F(1): (F(12, 5), F(1, 4), F(3, 2), F(3, 2), F(1), F(3, 4)),
        F(2): (F(3), F(1, 2), F(1), F(3), F(2), F(3, 2)),
        F(3): (F(4), F(3, 4), F(1, 2), F(9, 2), F(3), F(9, 4)),
        F(4): (F(6), F(1), F(0), F(6), F(4), F(3)),
    }
    for q, row in expected.items():
        assert sobolev_exponents(q) == row
    # The algebraic part of C_S^(-3q/2) is 3^(3q/4)/2^q.
    # Rationalize it exactly for q=1,2,3,4.
    rationalized = {
        F(1): (F(27, 16), 4),
        F(2): (F(27, 16), 2),
        F(3): (F(19683, 4096), 4),
        F(4): (F(27, 16), 1),
    }
    for q, (target, power) in rationalized.items():
        numerator_exp = 3 * q * power / 4
        denominator_exp = q * power
        assert numerator_exp.denominator == 1
        assert denominator_exp.denominator == 1
        value = F(3 ** int(numerator_exp), 2 ** int(denominator_exp))
        assert value == target


def main():
    check_temporal_jensen()
    check_periodic_derivative_cancels()
    check_finite_window_endpoint()
    check_sobolev_exponents()
    print("PASS: pointwise temporal Jensen and weighted-moment dominance")
    print("PASS: strict-gap, negative-instantaneous-stretching, and equality cases")
    print("PASS: finite-window enstrophy endpoint correction")
    print("PASS: exact Sobolev interpolation exponents for q=1,2,3,4")
    print("RESULT: pointwise-in-time enstrophy/Sobolev refinement is algebraically consistent")
    print("SCOPE: conditional necessary profile estimate; no profile or blow-up theorem")


if __name__ == "__main__":
    main()

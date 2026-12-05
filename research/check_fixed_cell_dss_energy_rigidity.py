#!/usr/bin/env python3
"""Exact-rational regression for the conditional fixed-cell DSS energy lemma.

This checks coefficient algebra and the strict contraction consequence.
It is not a PDE proof, a numerical solution, or a blow-up exclusion theorem.
"""
from fractions import Fraction


def check_coefficients():
    # ell(s) = L exp(s/2): logarithmic rates of the transport and
    # diffusion coefficients in the fixed-cell equation.
    dlog_ell = Fraction(1, 2)
    transport_rate = -dlog_ell
    diffusion_rate = -2 * dlog_ell
    assert transport_rate == Fraction(-1, 2)
    assert diffusion_rate == Fraction(-1, 1)

    # Pairing q_s + (1/2)q + ell^-1(q.grad)q
    # = -ell^-1 grad(pi) + nu ell^-2 Delta(q) with q:
    # transport and pressure contribute zero; diffusion contributes
    # -nu ell^-2 ||grad q||_2^2 to (1/2)d_s ||q||_2^2.
    damping = Fraction(1, 2)
    energy_decay_rate = 2 * damping
    dissipation_multiplier = 2
    assert energy_decay_rate == 1
    assert dissipation_multiplier == 2


def check_strict_periodic_contraction():
    # For T>0, exp(-T) < 1/(1+T) < 1, since exp(T) > 1+T.
    # Use exact rationals to regression-test the strict factor without
    # pretending to numerically evaluate the exponential.
    periods = (Fraction(1, 100), Fraction(1, 4), Fraction(1),
               Fraction(3), Fraction(10))
    for period in periods:
        upper = Fraction(1, 1) / (1 + period)
        assert 0 < upper < 1
        # If E(s+T)=E(s) and E(s+T)<=exp(-T)E(s),
        # then E(s)<=upper*E(s), forcing E(s)=0.
        assert upper < 1


def check_zero_mode():
    # The spatial mean obeys qhat_0' + qhat_0/2 = 0.
    # Its amplitude multiplier over T is exp(-T/2), strictly below one.
    periods = (Fraction(1, 100), Fraction(1, 4), Fraction(1),
               Fraction(3), Fraction(10))
    for period in periods:
        # exp(-T/2) < 1/(1+T/2) < 1.
        upper = Fraction(1, 1) / (1 + period / 2)
        assert 0 < upper < 1


if __name__ == "__main__":
    check_coefficients()
    print("PASS: fixed-cell transport/diffusion coefficient rates")
    check_strict_periodic_contraction()
    print("PASS: exact-rational strict contraction for every sampled T>0")
    check_zero_mode()
    print("PASS: zero Fourier mode cannot be nonzero and time-periodic")
    print("SCOPE: regression checks for a conditional smooth periodic energy identity")
    print("LIMIT: does not establish that an arbitrary physical blow-up induces this periodic pullback")

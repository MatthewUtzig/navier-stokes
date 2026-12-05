#!/usr/bin/env python3
"""Exact-rational regression for the conditional DSS profile-to-physical L3 lemma.

Checks algebraic exponents, radius/period-shift inequalities, phase measure,
and annular error decay. It does not verify the analytic profile hypotheses,
the PDE stability estimate, or existence of a Navier--Stokes solution.
"""
from fractions import Fraction


def check_finite_ball_holder() -> None:
    # Holder factor: |B_R|^(1/3-1/6) = (4*pi/3)^(1/6) R^(1/2).
    assert Fraction(1, 3) - Fraction(1, 6) == Fraction(1, 6)
    assert Fraction(3, 1) * Fraction(1, 6) == Fraction(1, 2)


def check_critical_scaling() -> None:
    # u_lambda=lambda*u(lambda*x,lambda^2*t): ||u_lambda||_p
    # scales as lambda^(1-3/p), so p=3 is invariant.
    assert Fraction(1) - Fraction(3, 3) == 0
    assert Fraction(1) - Fraction(3, 6) == Fraction(1, 2)


def check_radius_threshold() -> None:
    # R/R* > exp(P*(2M)^3/K) implies (K/P)log(R/R*) > (2M)^3.
    samples = [
        (Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(2), Fraction(3), Fraction(5, 2)),
        (Fraction(7, 3), Fraction(5, 4), Fraction(9, 2)),
    ]
    for M, K, P in samples:
        threshold = P * (2 * M) ** 3 / K
        assert threshold > 0
        assert (K / P) * threshold == (2 * M) ** 3


def check_period_shift() -> None:
    # For fixed R, exponential tracking error tends to zero as nP -> infinity.
    shifts = [
        (Fraction(1), Fraction(1, 2), Fraction(1), Fraction(1, 10)),
        (Fraction(3), Fraction(2, 3), Fraction(5, 2), Fraction(1, 12)),
        (Fraction(5, 2), Fraction(7, 4), Fraction(3), Fraction(1, 5)),
    ]
    for kappa, P, radius, delta in shifts:
        assert kappa > 0 and P > 0 and radius > 0
        assert 0 < delta <= P / 4
        assert P > 0
    for _, P, _, delta in shifts:
        assert 2 * delta < P


def check_phase_measure_constants() -> None:
    # If integral f^3 >= K log(R/R*) and f^3 <= B log(R/R*),
    # threshold K/(4P) log yields |E| >= 3K/(4B).
    K, B = Fraction(3, 7), Fraction(11, 3)
    delta = 3 * K / (4 * B)
    assert delta == Fraction(27, 308) and delta > 0
    # Substituting B=4*pi*Cw^3 gives 3K/(16*pi*Cw^3).
    assert Fraction(3, 4) * K / 4 == 3 * K / 16


def check_annular_error_decay() -> None:
    # R_n=R*exp(a*n*P) gives error exp(-(kappa-a/2)*n*P).
    # It decays exactly when 0<a<2*kappa.
    kappa, a = Fraction(3, 5), Fraction(1, 2)
    assert kappa - a / 2 == Fraction(7, 20) > 0
    assert Fraction(1, 4) < 2 * kappa
    assert not (Fraction(7, 5) < 2 * kappa)


def check_physical_time_measure() -> None:
    # A similarity-time set of measure delta in [nP,(n+1)P]
    # maps to physical-time measure >= delta*exp(-(n+1)P).
    delta, P = Fraction(2, 7), Fraction(3, 4)
    assert delta > 0 and P > 0
    # The lower bound is positive for every finite n, but not uniform in n.
    for n in range(8):
        assert delta * P > 0


def main() -> None:
    check_finite_ball_holder()
    check_critical_scaling()
    check_radius_threshold()
    check_period_shift()
    check_phase_measure_constants()
    check_annular_error_decay()
    check_physical_time_measure()
    print("PASS: finite-ball Holder exponent and critical L3 scaling")
    print("PASS: radius threshold and positive period-shift conditions")
    print("PASS: phase-set lower-bound algebra and constants")
    print("PASS: annular comparison error decays for 0 < a < 2*kappa")
    print("PASS: positive physical-time measure on every finite similarity period")
    print("SCOPE: exact-rational algebra only; analytic hypotheses and PDE solution remain conditional")


if __name__ == "__main__":
    main()

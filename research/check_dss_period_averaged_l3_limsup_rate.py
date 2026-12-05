"""Exact-rational algebra checks for the period-averaged DSS L3 limsup rate.

This validates constants and asymptotic algebra only. It does not certify a
DSS profile, the Navier-Stokes PDE, or the global H1 tracking estimate.
"""
from fractions import Fraction as F


def exact(value):
    if isinstance(value, bool) or not isinstance(value, (int, F)):
        raise ValueError("exact integer or Fraction required")
    return F(value)


def phase_measure_lower(K_lo, Cw_hi, theta, pi_hi=F(22, 7)):
    K_lo, Cw_hi, theta, pi_hi = map(
        exact, (K_lo, Cw_hi, theta, pi_hi)
    )
    if K_lo <= 0 or Cw_hi <= 0 or pi_hi <= 0 or not 0 < theta < 1:
        raise ValueError("invalid phase-measure enclosure")
    return (1 - theta) * K_lo / (4 * pi_hi * Cw_hi ** 3)


def radius_log_ratio(P, M, K_lo, theta, alpha):
    P, M, K_lo, theta, alpha = map(
        exact, (P, M, K_lo, theta, alpha)
    )
    if P <= 0 or M <= 0 or K_lo <= 0:
        raise ValueError("P, M, and K lower bound must be positive")
    if not 0 < theta < 1 or not 0 < alpha < 1:
        raise ValueError("theta and alpha must lie strictly between zero and one")
    return 1 + P * M ** 3 / (theta * K_lo * (1 - alpha) ** 3)


def profile_cube_lower_bound(P, M, K_lo, theta, alpha):
    P, M, K_lo, theta, alpha = map(
        exact, (P, M, K_lo, theta, alpha)
    )
    ell = radius_log_ratio(P, M, K_lo, theta, alpha)
    return theta * K_lo * ell / P


def limsup_coefficient(P, K_lo, lam, theta, alpha):
    P, K_lo, lam, theta, alpha = map(
        exact, (P, K_lo, lam, theta, alpha)
    )
    if P <= 0 or K_lo <= 0 or lam <= 0:
        raise ValueError("P, K, and lambda must be positive")
    if not 0 < theta < 1 or not 0 < alpha < 1:
        raise ValueError("theta and alpha must lie strictly between zero and one")
    return 2 * lam * theta * K_lo * (1 - alpha) ** 3 / P


def leading_time_coefficient(P, K_lo, lam, theta, alpha):
    P, K_lo, lam, theta, alpha = map(
        exact, (P, K_lo, lam, theta, alpha)
    )
    return P / (2 * lam * theta * K_lo * (1 - alpha) ** 3)


def check_radius_and_profile_amplitude():
    cases = [
        (F(2), F(3), F(3, 5), F(1, 2), F(1, 4)),
        (F(5, 3), F(7, 2), F(4, 7), F(3, 4), F(1, 5)),
        (F(1, 2), F(5), F(2, 3), F(9, 10), F(1, 10)),
    ]
    for P, M, K, theta, alpha in cases:
        ell = radius_log_ratio(P, M, K, theta, alpha)
        cube = profile_cube_lower_bound(P, M, K, theta, alpha)
        assert ell > 1
        assert cube > M ** 3 / (1 - alpha) ** 3


def check_phase_measure_and_limsup_coefficient():
    P, K, lam, Cw = F(3, 2), F(2, 5), F(7, 4), F(5, 3)
    for theta in (F(1, 2), F(3, 4), F(9, 10), F(99, 100)):
        delta = phase_measure_lower(K, Cw, theta)
        assert delta > 0
        for alpha in (F(1, 2), F(1, 4), F(1, 10), F(1, 100)):
            coeff = limsup_coefficient(P, K, lam, theta, alpha)
            lead = leading_time_coefficient(P, K, lam, theta, alpha)
            assert coeff > 0
            assert coeff * lead == 1
    coarse = limsup_coefficient(P, K, lam, F(1, 2), F(1, 2))
    sharp = limsup_coefficient(P, K, lam, F(99, 100), F(1, 100))
    assert sharp > coarse


def check_invalid_inputs_fail_closed():
    for args in (
        (0, 1, F(1, 2)),
        (F(1), 0, F(1, 2)),
        (F(1), F(1), 0),
        (F(1), F(1), 1),
    ):
        try:
            phase_measure_lower(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid phase inputs accepted: {args}")
    try:
        radius_log_ratio(F(1), F(1), F(1), F(0), F(1, 2))
    except ValueError:
        pass
    else:
        raise AssertionError("theta=0 accepted")
    try:
        limsup_coefficient(F(1), F(1), F(1), F(1, 2), F(1))
    except ValueError:
        pass
    else:
        raise AssertionError("alpha=1 accepted")
    try:
        phase_measure_lower(1.0, F(1), F(1, 2))
    except ValueError:
        pass
    else:
        raise AssertionError("floating-point input accepted")


def main():
    check_radius_and_profile_amplitude()
    check_phase_measure_and_limsup_coefficient()
    check_invalid_inputs_fail_closed()
    print("PASS: exact-rational target radius and profile L3 threshold")
    print("PASS: positive phase measure and asymptotic limsup coefficient")
    print("PASS: coefficient sharpens as theta -> 1 and alpha -> 0")
    print("PASS: invalid/floating-point inputs fail closed")
    print("LIMIT: PDE/profile/tracking hypotheses remain external")


if __name__ == "__main__":
    main()

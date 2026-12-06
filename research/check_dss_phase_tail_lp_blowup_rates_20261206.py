#!/usr/bin/env python3
"""Exact-rational checks for DSS phase-tail Lp blowup exponents."""
from fractions import Fraction as Q


def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


def check_kappa_identities() -> None:
    kappas = (Q(1, 20), Q(1, 16), Q(1, 10), Q(1, 8), Q(1, 6), Q(1, 5), Q(1, 5))
    for kappa in kappas:
        require(Q(0) < kappa < Q(1, 4), "kappa in stability range")
        alpha = Q(1, 4) / kappa - 1
        beta = Q(1, 2) - 2 * kappa
        require(alpha > 0, "positive shrinking-radius exponent")
        require(beta > 0, "positive physical blowup exponent")
        require(2 * kappa * alpha == beta, "alpha-beta identity")


def check_lp_log_exponent_identity() -> None:
    kappas = (Q(1, 20), Q(1, 16), Q(1, 10), Q(1, 8), Q(1, 6), Q(1, 5))
    dp_values = (Q(0), Q(1, 4), Q(1, 2), Q(5, 8), Q(1))
    for kappa in kappas:
        for dp in dp_values:
            original = Q(1, 3) - dp / (6 * kappa)
            phase_log = dp * (Q(1, 6) / kappa - Q(2, 3))
            simplified = Q(1, 3) - Q(2, 3) * dp
            require(original + phase_log == simplified, "logarithmic exponent cancellation")


def check_special_cases() -> None:
    # d_p = 1 - 3/p; 1/p = 0 for p=infinity.
    cases = (
        (Q(1, 3), Q(0), Q(1, 3)),   # p=3: no power, log^(1/3)
        (Q(1, 6), Q(1, 2), Q(0)),   # p=6: time^(beta/2), no log
        (Q(0), Q(1), Q(-1, 3)),    # p=infinity: time^beta / log^(1/3)
    )
    for inv_p, expected_dp, expected_log in cases:
        dp = 1 - 3 * inv_p
        require(dp == expected_dp, "special d_p")
        log_exponent = 2 * inv_p - Q(1, 3)
        require(log_exponent == expected_log, "special logarithmic exponent")


def check_rate_formula() -> None:
    for kappa in (Q(1, 20), Q(1, 10), Q(1, 8), Q(1, 5)):
        beta = Q(1, 2) - 2 * kappa
        for inv_p in (Q(1, 3), Q(1, 4), Q(1, 6), Q(0)):
            dp = 1 - 3 * inv_p
            time_exponent = dp * beta
            log_exponent = 2 * inv_p - Q(1, 3)
            require(time_exponent >= 0, "nonnegative time exponent for p>=3")
            if inv_p < Q(1, 3):
                require(time_exponent > 0, "positive time exponent for p>3")
            require(log_exponent == Q(2) * inv_p - Q(1, 3), "log exponent formula")


def main() -> None:
    check_kappa_identities()
    check_lp_log_exponent_identity()
    check_special_cases()
    check_rate_formula()
    print("PASS: DSS radius/time exponent identities")
    print("PASS: exact Lp logarithmic exponent cancellation")
    print("PASS: p=3, p=6 and p=infinity special cases")
    print("PASS: positive blowup exponents for p>3")


if __name__ == "__main__":
    main()

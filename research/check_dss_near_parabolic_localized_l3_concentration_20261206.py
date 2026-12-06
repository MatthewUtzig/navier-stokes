#!/usr/bin/env python3
"""Exact-rational scalar checks for near-parabolic localized DSS L3 transfer."""
from fractions import Fraction as Q
from math import isqrt


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def phase_measure_fraction(C_u: Q, b3: Q, alpha: Q) -> Q:
    require(Q(0) < alpha < b3 <= C_u, "invalid phase-tail parameters")
    delta = (b3 - alpha) / (C_u - alpha)
    require(Q(0) < delta < Q(1), "phase measure must lie strictly between zero and one")
    return delta


def check_phase_selector() -> int:
    cases = 0
    for C_u in (Q(1), Q(2), Q(5), Q(20)):
        for b3 in (C_u / 10, C_u / 2, 9 * C_u / 10):
            for fraction in (Q(1, 4), Q(1, 2), Q(3, 4)):
                alpha = fraction * b3
                delta = phase_measure_fraction(C_u, b3, alpha)
                require(delta * Q(1) > 0, "physical-time phase measure must be positive")
                cases += 1
    return cases


def check_sublinear_width_and_transfer() -> int:
    cases = 0
    P = Q(1)
    kappa = Q(1, 8)
    alpha = Q(1, 4)
    C_ann = Q(3)
    # ell_k=floor(sqrt(k)) is exact, diverges, and is sublinear in kP.
    for k in (64, 100, 1_000, 10_000, 1_000_000, 100_000_000):
        ell = isqrt(k)
        require(ell >= 1, "annular width must be at least one")
        require(Q(ell, k) <= Q(1, 8), "sample width ratio must be small")
        require(Q(ell) <= kappa * k * P, "annular error exponent split failed")
        require(Q(ell) <= Q(1, 4) * k * P, "shrinking-radius exponent split failed")

        error_exponent = Q(ell, 2) - kappa * k * P
        require(error_exponent <= -kappa * k * P / 2, "tracking error exponent must decay")
        radius_exponent = -k * P / 2 + ell
        require(radius_exponent <= -k * P / 4, "physical ball radius must shrink")

        # If ell <= kappa*k*P, then exp(ell/2-kappa*kP) <= exp(-x),
        # x=kappa*k*P/2. Use exp(-x) <= 1/(1+x) and cube the L3 margin.
        error_upper = C_ann / (1 + kappa * k * P / 2)
        require(8 * error_upper**3 <= alpha * ell, "cubic transfer margin failed")
        require(alpha * ell / 8 > 0, "localized cubic mass lower bound must be positive")
        cases += 1
    return cases


def check_period_measure_and_radius() -> int:
    cases = 0
    for P in (Q(1, 2), Q(1), Q(7, 3), Q(5)):
        for delta in (Q(1, 100), Q(1, 5), Q(1, 2), Q(9, 10)):
            require(P > 0 and delta > 0, "period and phase fraction must be positive")
            # The exact relative-time lower bound is delta*P/(exp(P)-1) > 0.
            require(delta * P > 0, "physical-time measure numerator must be positive")
            for k in (100, 1_000, 10_000):
                ell = isqrt(k)
                require(Q(ell) < k * P / 2, "sample physical radius must shrink")
                require(ell >= 1, "annular width must diverge along samples")
                cases += 1
    return cases


def check_parameter_rejection() -> int:
    invalid = (
        (Q(1), Q(0), Q(0)),
        (Q(1), Q(1, 2), Q(1, 2)),
        (Q(1), Q(2), Q(1)),
        (Q(0), Q(1, 2), Q(1, 4)),
    )
    for C_u, b3, alpha in invalid:
        try:
            phase_measure_fraction(C_u, b3, alpha)
        except AssertionError:
            pass
        else:
            raise AssertionError("invalid phase parameters were accepted")
    return len(invalid)


def main() -> None:
    phase_cases = check_phase_selector()
    scale_cases = check_sublinear_width_and_transfer()
    measure_cases = check_period_measure_and_radius()
    rejection_cases = check_parameter_rejection()
    print("DSS near-parabolic localized critical-L3 transfer: exact-rational checks passed")
    print("phase selector cases: " + str(phase_cases))
    print("sublinear width / transfer / shrinking radius cases: " + str(scale_cases))
    print("positive physical-time measure / radius cases: " + str(measure_cases))
    print("invalid parameter rejection cases: " + str(rejection_cases))
    print("scope: scalar algebra only; no PDE hypothesis or profile certificate is verified")


if __name__ == "__main__":
    main()

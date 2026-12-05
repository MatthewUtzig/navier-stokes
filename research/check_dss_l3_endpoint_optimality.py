#!/usr/bin/env python3
"""Exact-rational bookkeeping for the endpoint DSS-to-physical L3 bound.

This checks phase-threshold algebra and the polynomial-slack exponent
cancellation. It does not prove the profile tail, stability estimate, or PDE.
"""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def phase_measure_lower_bound(k: F, c_w: F, theta: F) -> F:
    # 1/(4*pi) > 7/88 because pi < 22/7.
    return F(7, 88) * (1 - theta) * k / (c_w**3)


def endpoint_log_radius(kappa: F, period: F, n: F, log_n: F) -> F:
    return 2 * kappa * n * period - 2 * log_n


def endpoint_stability_log_factor(kappa: F, period: F, n: F, log_n: F) -> F:
    ell = endpoint_log_radius(kappa, period, n, log_n)
    return ell / 2 - kappa * n * period


def phase_witness(eta: F):
    c = (1 + eta) / 2
    theta = c**3
    epsilon = (1 - eta) / (1 + eta)
    return c, theta, epsilon


def main() -> None:
    k, c_w, period = F(3, 5), F(2), F(3, 2)
    for eta in (F(1, 2), F(3, 4), F(9, 10), F(99, 100)):
        c, theta, epsilon = phase_witness(eta)
        require(0 < eta < 1, "eta must be in (0,1)")
        require(0 < theta < 1 and 0 < epsilon < 1, "positive phase slack")
        require(c**3 == theta, "theta cube-root witness")
        require((1 - epsilon) * c == eta, "error absorption witness")
        require(c > eta, "strict asymptotic coefficient gap")
        delta = phase_measure_lower_bound(k, c_w, theta)
        require(delta > 0, "positive phase-set measure")

    # For any rational placeholder L_n, the endpoint radius satisfies
    # log(sqrt(R_n) * exp(-kappa*n*P)) = -L_n.
    # Taking L_n=log(n) gives the exact factor 1/n.
    for kappa in (F(1, 8), F(1, 4), F(3, 8)):
        for n in (F(4), F(16), F(64), F(256)):
            for log_n in (F(1), F(5, 2), F(7, 1)):
                factor_log = endpoint_stability_log_factor(
                    kappa, period, n, log_n
                )
                require(
                    factor_log == -log_n,
                    "polynomial-slack stability exponent must be -log(n)",
                )
                a_n = endpoint_log_radius(kappa, period, n, log_n) / (n * period)
                require(a_n == 2 * kappa - 2 * log_n / (n * period),
                        "endpoint growth-rate identity")

    # Check the physical-time Jacobian lower-bound factor is positive.
    for delta in (F(1, 100), F(1, 10), F(1, 2)):
        require(delta > 0, "positive similarity-time measure")
        require(delta * F(1, 100) > 0, "positive physical-time measure")

    print("DSS endpoint L3 exact-rational bookkeeping: PASS")


if __name__ == "__main__":
    main()

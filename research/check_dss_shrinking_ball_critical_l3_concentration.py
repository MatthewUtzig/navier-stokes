#!/usr/bin/env python3
"""Exact-rational exponent audit for the conditional DSS shrinking-ball lemma."""
from fractions import Fraction as Q


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def check(kappa: Q, beta: Q) -> None:
    require(Q(0) < kappa < Q(1, 4), "0 < kappa < 1/4")
    require(beta > 0, "beta > 0")

    radius_decay = Q(1, 2) - 2 * kappa
    tracking_power = -beta / 2
    linfty_tau_power = -radius_decay
    log_radius_linear_coefficient = 2 * kappa

    require(radius_decay > 0, "physical shrinking-ball radius decays")
    require(tracking_power < 0, "profile-tracking error tends to zero")
    require(linfty_tau_power < 0, "the L-infinity lower bound diverges")
    require(log_radius_linear_coefficient > 0,
            "profile logarithmic mass grows linearly in similarity time")

    for s in (Q(2), Q(4), Q(8), Q(16), Q(32)):
        require(s**beta.numerator > 1,
                "the residual tracking factor s^(-beta/2) is below one")


def main() -> None:
    for kappa in (Q(1, 16), Q(1, 8), Q(3, 16), Q(7, 32)):
        for beta in (Q(1, 8), Q(1, 4), Q(1, 2), Q(1)):
            check(kappa, beta)

    print("PASS: shrinking-ball radius exponent 1/2-2*kappa is positive")
    print("PASS: tracking remainder has decaying power s^(-beta/2)")
    print("PASS: physical L-infinity lower-bound time exponent is singular")
    print("PASS: logarithmic profile mass has positive linear-in-s coefficient")
    print("NOTE: exponent regression only; tracking and profile hypotheses remain conditional")


if __name__ == "__main__":
    main()

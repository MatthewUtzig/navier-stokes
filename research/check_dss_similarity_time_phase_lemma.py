#!/usr/bin/env python3
"""Exact-rational checks for DSS logarithmic-time conversion factors."""

from fractions import Fraction as F


def main():
    # s=-log(tau), eta=-1/2 log(tau): s=2 eta.
    ds_deta = F(2)
    deta_dt_times_tau = F(1, 2)
    ds_dt_times_tau = F(1)
    assert ds_deta == 2
    assert ds_dt_times_tau == ds_deta * deta_dt_times_tau

    # A period P in s becomes P/2 in eta for W(eta)=U(2 eta).
    period_s = F(7, 3)
    period_eta = period_s / ds_deta
    assert period_eta == F(7, 6)

    # The measure conversion is ds=2 deta.
    eta_interval = F(5, 4)
    s_interval = ds_deta * eta_interval
    assert s_interval == F(5, 2)

    print("PASS: exact DSS similarity-time and period conversions")


if __name__ == "__main__":
    main()

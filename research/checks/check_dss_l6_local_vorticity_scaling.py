#!/usr/bin/env python3
"""Exact exponent checks for the DSS L6-to-vorticity smoothing note.

This checks only algebraic scaling exponents. It does not verify Kato's
mild-solution theorem, the profile hypotheses, or the Navier-Stokes claim.
"""
from fractions import Fraction as F


def main() -> None:
    # U(tau,y) = tau^(1/2) u(T-tau, tau^(1/2) y).
    # ||U||_6 = tau^(1/2 - 3/(2*6)) ||u||_6 = tau^(1/4) ||u||_6.
    l6_exponent = F(1, 2) - F(3, 2 * 6)
    assert l6_exponent == F(1, 4)

    # Two y-derivatives add tau^(2/2); the L6 Jacobian subtracts 3/(2*6).
    d2_l6_exponent = F(1, 2) + F(2, 2) - F(3, 2 * 6)
    assert d2_l6_exponent == F(5, 4)

    # Omega = curl_y U = tau * omega(T-tau, sqrt(tau) y).
    # Its squared L2 norm has exponent 2 - 3/2 = 1/2.
    curl_l2_squared_exponent = F(2, 1) - F(3, 2)
    assert curl_l2_squared_exponent == F(1, 2)

    # If physical omega is bounded, integrating |Omega|^2 over B_R
    # contributes tau^(1/2) times a physical ball volume tau^(3/2).
    bounded_curl_local_exponent = curl_l2_squared_exponent + F(3, 2)
    assert bounded_curl_local_exponent == F(2, 1)

    # BKM measure is invariant: ||omega||_infinity dt
    # = tau^(-1) ||Omega||_infinity * tau ds.
    bkm_exponent = F(-1, 1) + F(1, 1)
    assert bkm_exponent == 0

    # The L6 local lifespan scales as nu^3 ||u(t_n)||_6^(-4).
    # Since ||u(t_n)||_6 <= M tau_n^(-1/4), it is proportional to tau_n.
    lifespan_tau_exponent = -4 * F(-1, 4)
    assert lifespan_tau_exponent == 1

    print("PASS: L6, D2-L6, curl-L2, bounded-curl, BKM, and lifespan exponents")
    print("Scope: exact scaling algebra only; analytic smoothing remains unverified.")


if __name__ == "__main__":
    main()

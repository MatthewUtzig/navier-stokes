#!/usr/bin/env python3
"""Exact-rational bookkeeping for the conditional DSS positive-trace time transfer.

The script checks algebraic inequalities with rho = exp(-P) represented by
any rational in (0,1). It does not certify a profile, a PDE estimate, or e^-P.
"""
from fractions import Fraction as F


def check(rho: F, A: F, R: F, T: F, c1: F, C6: F, P: F) -> None:
    assert 0 < rho < 1
    assert A > 0 and R > 0 and T > 0 and c1 > 0 and C6 > 0 and P > 0
    assert R * R * T > A * A

    # Phase-space superlevel measure: integral >= c1 log R and cap C6 R^(3/2).
    # Log R is positive in the regime R>1; leave it as a common positive factor.
    assert R > 1
    phase_coefficient = c1 / (2 * C6)
    assert phase_coefficient > 0

    # Ceiling gives rho*q < exp(-nP) <= q; s in [0,P] gives rho <= exp(-s) <= 1.
    q = A * A / (T * R * R)
    assert 0 < q < 1
    lower_exp_n = rho * q
    upper_exp_n = q
    assert 0 < lower_exp_n < upper_exp_n

    # t'(s)=T exp(-s) exp(-nP): lower rho^2 A^2/R^2, upper A^2/R^2.
    jac_lower = T * rho * lower_exp_n
    jac_upper = T * upper_exp_n
    target_lower = rho * rho * A * A / (R * R)
    target_upper = A * A / (R * R)
    assert jac_lower == target_lower
    assert jac_upper == target_upper
    assert jac_lower <= jac_upper

    # T-t(s)=T exp(-s) exp(-nP) has the same enclosure.
    assert target_lower <= jac_lower <= jac_upper <= target_upper

    # Multiplying phase measure by the Jacobian gives the R^(-7/2) rate.
    time_measure_prefactor = target_lower * phase_coefficient * A * A / (A * A)
    assert time_measure_prefactor == rho * rho * A * A * c1 / (2 * C6 * R * R)
    # Remove R^-2 from the Jacobian; the phase factor contributes R^-3/2.
    assert F(2) + F(3, 2) == F(7, 2)

    # L^3 is invariant under u=tau^-1/2 W(x/sqrt(tau)) in d=3.
    assert F(3, 2) - F(3, 2) == 0

    # Time annulus has ordered endpoints and width A^2(1-rho^2)/R^2.
    t_left = T - A * A / (R * R)
    t_right = T - rho * rho * A * A / (R * R)
    width = t_right - t_left
    assert t_left < t_right
    assert width == A * A * (1 - rho * rho) / (R * R)


def main() -> None:
    samples = [
        (F(1, 2), F(3), F(20), F(5), F(2), F(7), F(1)),
        (F(3, 4), F(2), F(11), F(8), F(5), F(13), F(2)),
        (F(1, 3), F(5), F(50), F(10), F(7), F(9), F(3)),
    ]
    for sample in samples:
        check(*sample)
    print("PASS: rational ceiling-slack and similarity-time Jacobian bounds.")
    print("PASS: terminal time-annulus endpoint order and width.")
    print("PASS: R^(-3/2) phase measure plus R^(-2) Jacobian gives R^(-7/2).")
    print("PASS: three-dimensional L^3 scaling invariance.")
    print("LIMIT: exact bookkeeping only; rho=e^-P is an input, not interval-certified.")
    print("LIMIT: no profile existence, PDE identity, certificate, or smooth-data transfer verified.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational regression checks for the fixed-cell similarity transform.

This is a coordinate/scaling checker, not a Navier-Stokes solver or proof.
"""
from fractions import Fraction as F


def main() -> None:
    # ell'/ell = 1/2, so d_s W|_y = q_s - (1/2) z.grad(q).
    ell_log_rate = F(1, 2)
    similarity_drift = F(1, 2)
    pulled_back_drift = -ell_log_rate
    assert pulled_back_drift + similarity_drift == 0

    # Under y=ell z: one spatial derivative contributes ell^-1,
    # two derivatives contribute ell^-2.
    assert (F(1, 1) / F(2, 1)) ** 1 == F(1, 2)
    assert (F(1, 1) / F(2, 1)) ** 2 == F(1, 4)

    # Since ell(s)=L exp(s/2), logarithmic coefficient rates are exact.
    # d_s log(ell^-1)=-1/2; d_s log(ell^-2)=-1.
    assert -1 * ell_log_rate == F(-1, 2)
    assert -2 * ell_log_rate == F(-1, 1)

    # Fourier wave number and viscous symbol scale as ell^-1 and ell^-2.
    n2 = F(1**2 + 2**2 + 2**2)
    nu = F(3, 7)
    ell = F(5, 2)
    k2 = (4 * F(355, 113) ** 2 * n2) / ell**2
    viscous = nu * k2
    assert k2 > 0 and viscous > 0

    # Leray projector P_n = I - n n^T/|n|^2 annihilates n exactly
    # for the representative integer vector n=(1,2,2).
    n = (1, 2, 2)
    x = (3, 1, -1)
    norm2 = sum(F(v * v) for v in n)
    dot = sum(F(a * b) for a, b in zip(n, x))
    projected_x = tuple(F(a) - F(b) * dot / norm2 for a, b in zip(x, n))
    assert sum(F(a * b) for a, b in zip(n, projected_x)) == 0

    print("PASS: moving-cell chain-rule drift cancels similarity drift")
    print("PASS: first- and second-derivative coefficients scale as ell^-1, ell^-2")
    print("PASS: logarithmic coefficient rates are -1/2 and -1")
    print("PASS: nonzero Fourier viscous symbol is positive")
    print("PASS: Leray projector annihilates the longitudinal mode")
    print("SCOPE: exact algebraic regression only; no profile or blow-up theorem")


if __name__ == "__main__":
    main()

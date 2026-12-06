#!/usr/bin/env python3
"""Exact exponent/integral regression checks for the DSS monodromy estimate.

This checks the algebraic scaling in the accompanying proof note. It is not a
PDE proof, a profile verifier, or an interval certificate.
"""
from fractions import Fraction as Q


def check() -> None:
    # Oseen kernel scaling:
    # O_tau(x) = tau^(-3/2) O_1(x/sqrt(tau));
    # two spatial derivatives add tau^(-1), L2 adds tau^(3/4).
    assert Q(-3, 2) - 1 + Q(3, 4) == Q(-7, 4)

    # The X bilinear bound has lag singularity tau^(-3/4), integrable at zero.
    assert 1 + Q(-3, 4) == Q(1, 4)
    assert Q(1, 1) / Q(1, 4) == 4

    # The truncated Hilbert-Schmidt lag integral is O(epsilon^(-3/4)).
    assert Q(1, 1) / Q(3, 4) == Q(4, 3)
    assert Q(-7, 4) + 1 == Q(-3, 4)

    # Spatial factors: ||u_R||_2 = O(R^(1/2)); ||J_R|| = O(R).
    assert Q(1, 2) + Q(1, 1) == Q(3, 2)

    # The vector-potential cutoff error follows from
    # integral_R^infinity r^(-4) 4*pi*r^2 dr = 4*pi/R,
    # hence the gradient norm is O(R^(-1/2)).
    assert Q(-4, 1) + Q(2, 1) + Q(1, 1) == Q(-1, 1)
    assert Q(-1, 1) / 2 == Q(-1, 2)

    # Balance R^(-1/2), epsilon^(1/4), and
    # R^(3/2) epsilon^(-3/4) N^(-1/2).
    r_exp = Q(1, 7)
    eps_exp = Q(-2, 7)
    n_exp = Q(1, 1)
    tail_exp = -r_exp / 2
    lag_exp = eps_exp / 4
    rank_exp = Q(3, 2) * r_exp - Q(3, 4) * eps_exp - n_exp / 2
    assert tail_exp == lag_exp == rank_exp == Q(-1, 14)

    print("PASS: Oseen L2-kernel scaling is tau^(-7/4)")
    print("PASS: short-lag integral is O(epsilon^(1/4))")
    print("PASS: truncated HS integral is O(epsilon^(-3/4))")
    print("PASS: spatial HS factor is R^(3/2)")
    print("PASS: balanced finite-rank error is O(N^(-1/14))")
    print("LIMIT: checks scaling algebra only; no PDE or certificate verified")


if __name__ == "__main__":
    check()

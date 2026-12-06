#!/usr/bin/env python3
"""Exact scaling checks for the sharper DSS monodromy estimate.

This validates exponent algebra and elementary radial integrals only. It is
not a proof of the cutoff lemma, a profile verifier, or an interval certificate.
"""
from fractions import Fraction as Q
from math import factorial


def check() -> None:
    # Beta integral: integral_0^infty s^2/(1+s)^6 ds = B(3,3) = 1/30.
    assert Q(factorial(2) * factorial(2), factorial(5)) == Q(1, 30)

    # Profile-gradient tail: integral_{R/2}^infty r^(-4) dr is
    # (8/3) R^(-3); taking the L3 cube root gives R^(-1).
    assert Q(-4 + 1, 1) == Q(-3, 1)
    assert Q(-3, 1) / 3 == Q(-1, 1)

    # Annular cutoff derivatives are O(R^-2) on volume O(R^3),
    # so their L3 norm is O(R^-1).
    assert Q(-2, 1) + Q(3, 1) / 3 == Q(-1, 1)

    # L2 heat-gradient estimate gives tau^(-1/2), whose short-lag
    # integral is 2 epsilon^(1/2).
    assert Q(-1, 2) + 1 == Q(1, 2)
    assert Q(1, 1) / Q(1, 2) == 2

    # The unchanged Hilbert-Schmidt term is R^(3/2) epsilon^(-3/4) N^(-1/2).
    assert Q(1, 2) + Q(1, 1) == Q(3, 2)
    assert Q(-7, 4) + 1 == Q(-3, 4)

    # Balance R^(-1), epsilon^(1/2), and the rank term with
    # R=N^(1/8), epsilon=N^(-1/4).
    r_exp = Q(1, 8)
    eps_exp = Q(-1, 4)
    n_exp = Q(1, 1)
    spatial_exp = -r_exp
    short_lag_exp = eps_exp / 2
    rank_exp = Q(3, 2) * r_exp - Q(3, 4) * eps_exp - n_exp / 2
    assert spatial_exp == short_lag_exp == rank_exp == Q(-1, 8)

    # N^(-1/8) is asymptotically sharper than the previous N^(-1/14).
    assert Q(1, 8) > Q(1, 14)

    print("PASS: profile-gradient L3 tail scales as R^(-1)")
    print("PASS: annular vector-potential cutoff terms scale as R^(-1)")
    print("PASS: smooth-coefficient short-lag integral scales as epsilon^(1/2)")
    print("PASS: Hilbert-Schmidt rank term has the stated exponents")
    print("PASS: balanced finite-rank error is O(N^(-1/8)), sharper than N^(-1/14)")
    print("LIMIT: exponent and integral checks only; no PDE profile or certificate verified")


if __name__ == "__main__":
    check()

#!/usr/bin/env python3
"""Exact scaling checks for the sharper DSS monodromy estimate.

This validates exponent algebra and elementary radial integrals only. It is
not a proof of the cutoff lemma, a profile verifier, or an interval certificate.
"""
from fractions import Fraction as Q
from math import factorial


def require(condition: bool, message: str) -> None:
    """Optimization-safe assertion for proof-check scripts."""
    if not condition:
        raise AssertionError(message)


def check() -> None:
    # Beta integral: integral_0^infty s^2/(1+s)^6 ds = B(3,3) = 1/30.
    require(Q(factorial(2) * factorial(2), factorial(5)) == Q(1, 30), "Beta(3,3) integral")
    require(Q(4, 1) * Q(1, 30) == Q(2, 15), "radial profile-gradient coefficient")
    require(Q(1, 3) * Q(2, 1) ** 3 == Q(8, 3), "exterior r^(-4) tail coefficient")

    # Profile-gradient tail: integral_{R/2}^infty r^(-4) dr is
    # (8/3) R^(-3); taking the L3 cube root gives R^(-1).
    require(Q(-4 + 1, 1) == Q(-3, 1), "radial tail exponent")
    require(Q(-3, 1) / 3 == Q(-1, 1), "radial tail L3 exponent")

    # Annular cutoff derivatives are O(R^-2) on volume O(R^3),
    # so their L3 norm is O(R^-1).
    require(Q(-2, 1) + Q(3, 1) / 3 == Q(-1, 1), "annular cutoff L3 exponent")

    # L2 heat-gradient estimate gives tau^(-1/2), whose short-lag
    # integral is 2 epsilon^(1/2).
    require(Q(-1, 2) + 1 == Q(1, 2), "short-lag exponent")
    require(Q(1, 1) / Q(1, 2) == 2, "short-lag integral factor")

    # The unchanged Hilbert-Schmidt term is R^(3/2) epsilon^(-3/4) N^(-1/2).
    require(Q(1, 2) + Q(1, 1) == Q(3, 2), "Hilbert-Schmidt radius exponent")
    require(Q(-7, 4) + 1 == Q(-3, 4), "Hilbert-Schmidt time exponent")

    # Balance R^(-1), epsilon^(1/2), and the rank term with
    # R=N^(1/8), epsilon=N^(-1/4).
    r_exp = Q(1, 8)
    eps_exp = Q(-1, 4)
    n_exp = Q(1, 1)
    spatial_exp = -r_exp
    short_lag_exp = eps_exp / 2
    rank_exp = Q(3, 2) * r_exp - Q(3, 4) * eps_exp - n_exp / 2
    require(spatial_exp == short_lag_exp == rank_exp == Q(-1, 8), "balanced N^(-1/8) exponents")

    # N^(-1/8) is asymptotically sharper than the previous N^(-1/14).
    require(Q(1, 8) > Q(1, 14), "improvement over N^(-1/14)")

    print("PASS: exact beta/radial integral coefficients")
    print("PASS: profile-gradient L3 tail scales as R^(-1)")
    print("PASS: annular vector-potential cutoff terms scale as R^(-1)")
    print("PASS: smooth-coefficient short-lag integral scales as epsilon^(1/2)")
    print("PASS: Hilbert-Schmidt rank term has the stated exponents")
    print("PASS: balanced finite-rank error is O(N^(-1/8)), sharper than N^(-1/14)")
    print("LIMIT: exponent and integral checks only; no PDE profile or certificate verified")


if __name__ == "__main__":
    check()

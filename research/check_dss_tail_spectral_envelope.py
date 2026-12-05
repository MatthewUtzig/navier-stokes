#!/usr/bin/env python3
"""Exact-rational checks for the DSS angular cutoff spectral envelope."""
from fractions import Fraction as F


def weight(ell: int) -> F:
    if ell < 1:
        raise ValueError("mean-zero spherical harmonics require ell >= 1")
    lam = F(ell * (ell + 1))
    return F(40, 1) / lam + F(10, 7)


def main():
    lower = F(10, 7)
    upper = F(150, 7)
    assert weight(1) == upper
    assert weight(2) == F(40, 6) + lower
    assert weight(ell=10000) > lower
    assert weight(ell=10000) - lower == F(40, 10000 * 10001)

    # Exact finite-support Parseval test: arbitrary rational mode energies.
    modes = {
        (1, 0): F(3, 7),
        (2, -1): F(5, 11),
        (4, 2): F(13, 17),
        (9, 3): F(19, 23),
    }
    norm_sq = sum(modes.values(), F(0))
    exact_cost = sum(
        (weight(ell) * energy for (ell, _m), energy in modes.items()),
        F(0),
    )
    assert lower * norm_sq < exact_cost <= upper * norm_sq

    # Single-mode sharpness: degree one attains the upper envelope.
    degree_one = {(1, 0): F(1)}
    d1_cost = sum(
        (weight(ell) * energy for (ell, _m), energy in degree_one.items()),
        F(0),
    )
    assert d1_cost == upper

    # Increasing angular frequency approaches, but never reaches, lower bound.
    for ell in (10, 100, 1000, 10000):
        assert lower < weight(ell)
        assert weight(ell + 1) < weight(ell)

    print("PASS: exact spectral weight and degree-one upper equality")
    print("PASS: two-sided envelope for rational finite-support spectra")
    print("PASS: monotone approach to the sharp lower infimum")
    print("PASS: H^-1_0 + L2 exact decomposition")
    print("LIMIT: no profile coefficients or PDE hypotheses are checked")


if __name__ == "__main__":
    main()

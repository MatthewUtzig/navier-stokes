#!/usr/bin/env python3
"""Exact-rational algebra checks for the NS-28 DSS Betchov weight.

These checks validate the displayed scalar formulas only. They do not test
the PDE identities, decay hypotheses, or existence of a DSS profile.
"""
from fractions import Fraction as F


def sigma_sq(r: F) -> F:
    return F(27, 4) * r * r / (1 + r) ** 3


def delta_min(r: F) -> F:
    if r <= F(1, 2):
        return (1 + 4 * r) / (4 * (1 + r) ** 2)
    return F(1, 3)


def kappa_r(r: F) -> F:
    if r <= F(1, 2):
        return 27 * r * r / ((1 + r) * (1 + 4 * r))
    return F(81, 4) * r * r / (1 + r) ** 3


def kappa_mu(mu: F) -> F:
    if mu >= F(1, 3):
        return F(27, 2) * (1 - 2 * mu) ** 2 / (2 - 3 * mu)
    return F(81, 2) * mu * (1 - 2 * mu) ** 2


def high_skew_coefficient(h: F) -> F:
    return 3 + F(27, 2) / (1 + h)


def main() -> None:
    half, two = F(1, 2), F(2)
    assert kappa_r(F(0)) == 0
    assert kappa_r(half) == F(3, 2)
    assert kappa_r(two) == 3
    assert kappa_r(half) == sigma_sq(half) / delta_min(half)

    samples = [F(i, 100) for i in range(201)]
    values = [kappa_r(r) for r in samples]
    assert all(values[i] <= values[i + 1] for i in range(len(values) - 1))
    assert all(F(0) <= value <= F(3) for value in values)

    for r in samples:
        assert kappa_r(r) == sigma_sq(r) / delta_min(r)
        mu = 1 / (2 * (1 + r))
        assert kappa_mu(mu) == kappa_r(r)
        if r <= half:
            # Numerator of kappa_-' after clearing positive denominators.
            assert 27 * r * (2 + 5 * r) >= 0
        else:
            # Numerator of kappa_+' after clearing positive denominators.
            assert F(81, 4) * r * (2 - r) >= 0

    assert high_skew_coefficient(F(0)) == F(33, 2)
    assert high_skew_coefficient(F(1, 2)) == 12
    assert high_skew_coefficient(F(1)) == F(39, 4)
    assert F(3) + F(81, 8) / F(3, 2) == F(39, 4)

    hs = [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]
    cs = [high_skew_coefficient(h) for h in hs]
    assert all(cs[i] >= cs[i + 1] for i in range(len(cs) - 1))
    print("PASS: exact-rational kappa identities, monotonicity, endpoints, and moment coefficients")


if __name__ == "__main__":
    main()

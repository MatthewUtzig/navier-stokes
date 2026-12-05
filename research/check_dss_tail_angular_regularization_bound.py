#!/usr/bin/env python3
"""Exact-rational regression for the angular-regularity cutoff bound."""
from fractions import Fraction as F


def moments(modes):
    # modes: (ell, m) -> rational |a_lm|^2
    mass = sum(modes.values(), F(0))
    gradient = sum(
        (F(ell * (ell + 1)) * energy for (ell, _m), energy in modes.items()),
        F(0),
    )
    hminus1 = sum(
        (energy / F(ell * (ell + 1)) for (ell, _m), energy in modes.items()),
        F(0),
    )
    return mass, gradient, hminus1


def verify(modes):
    mass, gradient, hminus1 = moments(modes)
    assert mass > 0 and gradient > 0
    assert hminus1 >= mass * mass / gradient
    exact_weighted = 40 * hminus1 + F(10, 7) * mass
    lower = 40 * mass * mass / gradient + F(10, 7) * mass
    assert exact_weighted >= lower
    return exact_weighted, lower


def main():
    # Single degree: Cauchy-Schwarz equality.
    single = {(2, 0): F(3, 7), (2, 1): F(5, 11)}
    exact, lower = verify(single)
    assert exact == lower

    # Two distinct degrees: strict inequality.
    mixed = {(1, 0): F(2, 5), (3, -1): F(7, 13)}
    exact, lower = verify(mixed)
    assert exact > lower

    # Scaling A -> c A: M^2 and Q scale by c^2, cost by c^2.
    c2 = F(11, 9)
    scaled = {key: c2 * value for key, value in mixed.items()}
    e0, l0 = verify(mixed)
    e1, l1 = verify(scaled)
    assert e1 == c2 * e0 and l1 == c2 * l0

    # A valid external upper bound Q <= Qmax preserves the lower bound.
    mass, gradient, hminus1 = moments(mixed)
    qmax = 2 * gradient
    qmax_lower = 40 * mass * mass / qmax + F(10, 7) * mass
    assert qmax_lower <= 40 * mass * mass / gradient + F(10, 7) * mass
    assert qmax_lower <= 40 * hminus1 + F(10, 7) * mass

    print("PASS: exact Cauchy-Schwarz angular interpolation")
    print("PASS: equality on single-degree spectra")
    print("PASS: strictness on mixed-degree spectra")
    print("PASS: homogeneous amplitude scaling")
    print("PASS: conservative Q upper-bound substitution")
    print("LIMIT: no actual profile data or PDE hypotheses checked")


if __name__ == "__main__":
    main()

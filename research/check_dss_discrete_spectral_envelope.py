#!/usr/bin/env python3
"""Exact-rational regression for the sharp discrete spherical spectrum bound."""
from fractions import Fraction as F


def lam(ell: int) -> F:
    if not isinstance(ell, int) or ell < 1:
        raise ValueError("ell must be an integer >= 1")
    return F(ell * (ell + 1))


def chord_lower_bound(mu: F) -> F:
    if mu < lam(1):
        raise ValueError("mean eigenvalue is below the spectrum")
    k = 1
    while lam(k + 1) < mu:
        k += 1
    lo, hi = lam(k), lam(k + 1)
    if mu == lo:
        return F(1, 1) / lo
    if mu == hi:
        return F(1, 1) / hi
    return ((hi - mu) / (hi - lo)) / lo + ((mu - lo) / (hi - lo)) / hi


def spectral_moments(modes):
    mass = sum(modes.values(), F(0))
    q = sum((lam(ell) * w for ell, w in modes.items()), F(0))
    s = sum((w / lam(ell) for ell, w in modes.items()), F(0))
    if mass <= 0:
        raise ValueError("positive mass required")
    return mass, q, s


def test_chord_is_convex_and_slopes_increase():
    slopes = []
    for k in range(1, 30):
        lo, hi = lam(k), lam(k + 1)
        slopes.append((F(1, 1) / hi - F(1, 1) / lo) / (hi - lo))
    assert all(a < b for a, b in zip(slopes, slopes[1:]))


def test_adjacent_two_degree_mixture_is_sharp():
    for k in range(1, 20):
        lo, hi = lam(k), lam(k + 1)
        theta = F(2, 7)
        mu = (1 - theta) * lo + theta * hi
        modes = {k: 1 - theta, k + 1: theta}
        mass, q, s = spectral_moments(modes)
        assert mass == 1
        assert q == mu
        assert s == chord_lower_bound(mu)


def test_arbitrary_finite_spectra_obey_bound():
    cases = (
        {1: F(3, 7), 2: F(5, 11), 4: F(13, 17), 9: F(19, 23)},
        {2: F(1, 3), 5: F(2, 7), 8: F(4, 9)},
        {1: F(5, 2), 3: F(7, 4), 12: F(2, 5)},
    )
    for modes in cases:
        mass, q, s = spectral_moments(modes)
        mu = q / mass
        assert s >= mass * chord_lower_bound(mu)


def test_strict_improvement_over_cauchy_schwarz():
    for mu in (F(3), F(7), F(13), F(31, 2), F(101)):
        # Skip eigenvalues: at eigenvalues both bounds coincide.
        if any(mu == lam(k) for k in range(1, 20)):
            continue
        assert chord_lower_bound(mu) > F(1, 1) / mu


def test_endpoint_equality_and_degree_one():
    for k in range(1, 20):
        assert chord_lower_bound(lam(k)) == F(1, 1) / lam(k)
    assert chord_lower_bound(F(2)) == F(1, 2)


def test_cutoff_cost_substitution():
    mass = F(7, 5)
    mu = F(7)
    q = mass * mu
    lower = mass * (40 * chord_lower_bound(mu) + F(10, 7))
    # For mu=7, interpolate between eigenvalues 6 and 12:
    # L(7) = (5/6)(1/6) + (1/6)(1/12) = 11/72.
    assert chord_lower_bound(mu) == F(11, 72)
    assert lower == F(95, 9)
    assert q == F(49, 5)


def main():
    tests = (
        test_chord_is_convex_and_slopes_increase,
        test_adjacent_two_degree_mixture_is_sharp,
        test_arbitrary_finite_spectra_obey_bound,
        test_strict_improvement_over_cauchy_schwarz,
        test_endpoint_equality_and_degree_one,
        test_cutoff_cost_substitution,
    )
    for test in tests:
        test()
        print(f"PASS: {test.__name__}")
    print("LIMIT: exact spectral algebra only; no profile coefficients or PDE theorem")


if __name__ == "__main__":
    main()

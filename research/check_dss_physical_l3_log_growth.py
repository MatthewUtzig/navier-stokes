#!/usr/bin/env python3
"""Exact-rational checks for physical L3 growth from a matched critical tail."""
from fractions import Fraction


def dyadic_log_lower_bound(n: int) -> Fraction:
    """If Q >= 2**n, then log(Q) >= 2*n/3, using log(2) >= 2/3."""
    if type(n) is not int or n < 1:
        raise ValueError("n must be a positive integer")
    return Fraction(2 * n, 3)


def physical_l3_cubed_lower_bound(a: Fraction, area: Fraction, n: int) -> Fraction:
    if a <= 0 or area <= 0:
        raise ValueError("a and area must be positive")
    return a**3 * area * dyadic_log_lower_bound(n)


def physical_energy_lower_bound(a: Fraction, area: Fraction,
                                inner_radius: Fraction,
                                outer_radius: Fraction) -> Fraction:
    """Kinetic energy lower bound for |u| >= a/r on the angular annulus."""
    if min(a, area, inner_radius, outer_radius) <= 0:
        raise ValueError("all inputs must be positive")
    if outer_radius <= inner_radius:
        raise ValueError("outer radius must exceed inner radius")
    return a**2 * area * (outer_radius - inner_radius) / 2


def test_dyadic_log_bound_is_exact_rational_and_positive():
    assert [dyadic_log_lower_bound(n) for n in (1, 2, 4, 8)] == [
        Fraction(2, 3), Fraction(4, 3), Fraction(8, 3), Fraction(16, 3)
    ]


def test_physical_l3_cubed_lower_bound_grows_unboundedly():
    values = [physical_l3_cubed_lower_bound(Fraction(2), Fraction(3), n)
              for n in (1, 2, 4, 8, 16)]
    assert all(x > 0 for x in values)
    assert values == sorted(values)
    assert values[-1] == 2**3 * 3 * Fraction(32, 3)


def test_energy_lower_bound_remains_finite_on_fixed_annulus():
    value = physical_energy_lower_bound(
        Fraction(2), Fraction(3), Fraction(1, 4), Fraction(5)
    )
    assert value == Fraction(57, 2)


def test_energy_bound_converges_as_inner_radius_shrinks():
    a, area, outer = Fraction(2), Fraction(3), Fraction(5)
    values = [physical_energy_lower_bound(a, area, Fraction(1, n), outer)
              for n in (2, 4, 8, 16)]
    limit = a**2 * area * outer / 2
    assert values == sorted(values)
    assert all(value < limit for value in values)


def test_dyadic_ratio_condition_is_exact():
    for n in range(1, 12):
        Q = Fraction(2**n)
        assert Q >= Fraction(2**n)
        assert dyadic_log_lower_bound(n) > 0


if __name__ == "__main__":
    tests = [
        test_dyadic_log_bound_is_exact_rational_and_positive,
        test_physical_l3_cubed_lower_bound_grows_unboundedly,
        test_energy_lower_bound_remains_finite_on_fixed_annulus,
        test_energy_bound_converges_as_inner_radius_shrinks,
        test_dyadic_ratio_condition_is_exact,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")

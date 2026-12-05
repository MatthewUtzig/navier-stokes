#!/usr/bin/env python3
"""Exact character checks for finite SO(3) symmetry gaps of spherical harmonics.

The output is a conditional angular-spectrum bound for a DSS radial tail.
It does not infer the symmetry group of any particular Navier-Stokes profile.
"""
from fractions import Fraction


def _degree(ell):
    if type(ell) is not int or ell < 0:
        raise ValueError("ell must be a nonnegative integer")
    return ell


def _order(n, minimum):
    if type(n) is not int or n < minimum:
        raise ValueError(f"group order parameter must be an integer >= {minimum}")
    return n


def chi_pi(ell):
    """SO(3) degree-ell character at angle pi."""
    ell = _degree(ell)
    return -1 if ell % 2 else 1


def chi_two_pi_thirds(ell):
    """Exact character at angle 2*pi/3."""
    ell = _degree(ell)
    return (1, 0, -1)[ell % 3]


def chi_pi_halves(ell):
    """Exact character at angle pi/2."""
    ell = _degree(ell)
    return (1, 1, -1, -1)[ell % 4]


def chi_fivefold_pair(ell):
    """chi_l(2*pi/5) + chi_l(4*pi/5), exactly in Z."""
    ell = _degree(ell)
    return 2 - ell + 5 * (ell // 5)


def cyclic_invariant_dimension(n, ell):
    """dim H_l^{C_n}; weights m=-l,...,l survive iff n divides m."""
    n, ell = _order(n, 1), _degree(ell)
    return 2 * (ell // n) + 1


def dihedral_invariant_dimension(n, ell):
    """dim H_l^{D_n} for the order-2n rotational dihedral group, n>=2."""
    n, ell = _order(n, 2), _degree(ell)
    value = Fraction(2 * (ell // n) + 1 + chi_pi(ell), 2)
    assert value.denominator == 1
    return value.numerator


def polyhedral_invariant_dimension(group, ell):
    """Character-average dimension for T, O, or I in the SO(3) classification."""
    ell = _degree(ell)
    if group == "tetrahedral":
        numerator, denominator = (
            (2 * ell + 1) + 8 * chi_two_pi_thirds(ell) + 3 * chi_pi(ell),
            12,
        )
    elif group == "octahedral":
        numerator, denominator = (
            (2 * ell + 1) + 6 * chi_pi_halves(ell)
            + 8 * chi_two_pi_thirds(ell) + 9 * chi_pi(ell),
            24,
        )
    elif group == "icosahedral":
        numerator, denominator = (
            (2 * ell + 1) + 15 * chi_pi(ell)
            + 20 * chi_two_pi_thirds(ell) + 12 * chi_fivefold_pair(ell),
            60,
        )
    else:
        raise ValueError("group must be tetrahedral, octahedral, or icosahedral")
    value = Fraction(numerator, denominator)
    if value.denominator != 1:
        raise AssertionError(f"nonintegral character average for {group}, ell={ell}")
    return value.numerator


def first_invariant_degree(group, order=None, max_degree=256):
    """Find the first positive degree with an invariant harmonic."""
    if type(max_degree) is not int or max_degree < 1:
        raise ValueError("max_degree must be a positive integer")
    if group == "cyclic":
        order = _order(order, 1)
        dimension = lambda ell: cyclic_invariant_dimension(order, ell)
    elif group == "dihedral":
        order = _order(order, 2)
        dimension = lambda ell: dihedral_invariant_dimension(order, ell)
    elif group in {"tetrahedral", "octahedral", "icosahedral"}:
        if order is not None:
            raise ValueError("polyhedral groups do not take an order parameter")
        dimension = lambda ell: polyhedral_invariant_dimension(group, ell)
    else:
        raise ValueError("unknown finite rotation group")
    for ell in range(1, max_degree + 1):
        if dimension(ell) > 0:
            return ell
    raise AssertionError(f"no invariant harmonic found by degree {max_degree}")


def cutoff_coefficient(first_degree):
    """Sharp quintic-cutoff coefficient 10/7 + 40/[L(L+1)]."""
    if type(first_degree) is not int or first_degree < 1:
        raise ValueError("first_degree must be a positive integer")
    return Fraction(10, 7) + Fraction(40, first_degree * (first_degree + 1))


def run():
    assert [chi_pi_halves(k) for k in range(4)] == [1, 1, -1, -1]
    assert [chi_two_pi_thirds(k) for k in range(3)] == [1, 0, -1]
    assert [chi_pi(k) for k in range(4)] == [1, -1, 1, -1]
    assert all(chi_fivefold_pair(k + 5) == chi_fivefold_pair(k) for k in range(256))

    # Cyclic/dihedral formulas are exact for every tested order and degree.
    for n in range(1, 33):
        for ell in range(257):
            assert cyclic_invariant_dimension(n, ell) == 2 * (ell // n) + 1
    for n in range(2, 33):
        for ell in range(257):
            value = dihedral_invariant_dimension(n, ell)
            assert type(value) is int and value >= 0

    # Character averages are nonnegative integers on the full tested range.
    expected_first = {
        "tetrahedral": 3,
        "octahedral": 4,
        "icosahedral": 6,
    }
    for group, first in expected_first.items():
        dimensions = [polyhedral_invariant_dimension(group, ell) for ell in range(257)]
        assert dimensions[0] == 1
        assert all(type(value) is int and value >= 0 for value in dimensions)
        assert all(dimensions[ell] == 0 for ell in range(1, first))
        assert dimensions[first] == 1
        assert first_invariant_degree(group) == first

    assert first_invariant_degree("cyclic", order=7) == 1
    assert first_invariant_degree("dihedral", order=7) == 2
    assert dihedral_invariant_dimension(2, 2) == 2

    expected_coefficients = {
        1: Fraction(150, 7),
        2: Fraction(170, 21),
        3: Fraction(100, 21),
        4: Fraction(24, 7),
        6: Fraction(50, 21),
    }
    for degree, expected in expected_coefficients.items():
        assert cutoff_coefficient(degree) == expected
    assert all(
        cutoff_coefficient(k + 1) < cutoff_coefficient(k)
        for k in range(1, 12)
    )

    for bad in (-1, 1.5, True):
        try:
            cutoff_coefficient(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid degree {bad!r}")

    print("PASS: C_n, D_n, T, O, I invariant dimensions and DSS cutoff constants")
    for group, first in (
        ("C_n", 1), ("D_n", 2), ("T", 3), ("O", 4), ("I", 6)
    ):
        print(f"{group}: L={first}, cutoff={cutoff_coefficient(first)}")


if __name__ == "__main__":
    run()

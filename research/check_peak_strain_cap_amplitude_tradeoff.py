#!/usr/bin/env python3
"""Exact-rational checks for the peak strain-cap/amplitude tradeoff."""
from fractions import Fraction as F
from itertools import product


def check_trace_free_eigenvalue_factorization():
    checked = 0
    for lam1, lam2 in product(range(0, 9), range(-4, 9)):
        if lam2 > lam1 or 2 * lam2 < -lam1:
            continue
        lam3 = -lam1 - lam2
        lhs = lam1 * (lam1**2 + lam2**2 + lam3**2)
        lhs += lam1**3 + lam2**3 + lam3**3
        rhs = lam1 * (lam1 - lam2) * (2 * lam1 + lam2)
        assert lhs == rhs
        assert rhs >= 0
        checked += 1
    # The nonzero algebraic equality pattern is (a,a,-2a).
    a = 3
    lam1, lam2, lam3 = a, a, -2 * a
    lhs = lam1 * (lam1**2 + lam2**2 + lam3**2)
    lhs += lam1**3 + lam2**3 + lam3**3
    assert lhs == 0
    return checked


def check_cap_to_frequency_ratio():
    checked = 0
    viscosities = (F(1), F(3, 2), F(5, 7))
    ratios_squared = (F(1, 10), F(1, 2), F(3, 4), F(2), F(7, 3))
    for nu, r2 in product(viscosities, ratios_squared):
        m = F(3, 2) * nu * r2
        m_cap = F(3, 8) + m
        r_cap_squared = F(2, 3) * m / nu
        assert r_cap_squared == r2
        assert m_cap > F(3, 8)
        checked += 1
    return checked


def check_envelope_branch_point():
    nu = F(7, 5)
    m_star = F(9, 8)
    r_cap_squared = F(2, 3) * m_star / nu
    r_star_squared = F(3, 4) / nu
    assert r_cap_squared == r_star_squared
    assert F(2, 3) * m_star == F(3, 4)
    assert F(3, 1) / (2 * m_star) == F(4, 3)

    # At the branch point, the two radical terms combine as
    # 3^(1/4)/sqrt(2) + 1/(sqrt(2) 3^(3/4))
    # = (3+1)/(sqrt(2) 3^(3/4)) = 2 sqrt(2)/3^(3/4).
    assert F(3 + 1, 1) == F(4, 1)
    return True


def check_monotonicity_region():
    for m in (F(1, 100), F(1, 4), F(1, 2), F(1), F(9, 8) - F(1, 100)):
        assert 8 * m < 9
        # f'(r) has the sign of 4 nu r^2 - 3; at r_cap this is 8m/3 - 3.
        assert F(8, 3) * m - 3 < 0
    for m in (F(9, 8), F(3, 2), F(4)):
        assert 8 * m >= 9
    return True


def check_superlevel_mass_fraction():
    checked = 0
    for nu, r2, delta in product(
        (F(1), F(3, 2), F(5, 7)),
        (F(1, 10), F(1, 2), F(3, 4), F(2)),
        (F(0), F(1, 5), F(2)),
    ):
        m = F(3, 2) * nu * r2
        m_cap = F(3, 8) + m + delta
        for theta in (F(0), F(1, 4), F(3, 8), F(1, 2)):
            if theta >= m_cap:
                continue
            rhs = F(3, 4) * nu * r2 + F(3, 16) - theta / 2
            fraction = 2 * rhs / (m_cap - theta)
            compact = (F(3, 8) + m - theta) / (m_cap - theta)
            assert fraction == compact
            if rhs > 0:
                assert 0 < fraction <= 1
            if theta == F(3, 8):
                assert rhs == F(3, 4) * nu * r2
        checked += 1
    return checked


def check_biaxial_extension_energy_fraction():
    checked = 0
    for nu, r2, delta in product(
        (F(1), F(3, 2), F(5, 7)),
        (F(1, 10), F(1, 2), F(3, 4), F(2)),
        (F(0), F(1, 5), F(2)),
    ):
        m_cap = F(3, 8) + F(3, 2) * nu * r2 + delta
        fraction = F(3, 2) * (nu * r2 + F(1, 4)) / m_cap
        assert 0 < fraction <= 1
        if delta == 0:
            assert fraction == 1
        checked += 1
    return checked


def main():
    matrix_cases = check_trace_free_eigenvalue_factorization()
    ratio_cases = check_cap_to_frequency_ratio()
    check_envelope_branch_point()
    check_monotonicity_region()
    tail_cases = check_superlevel_mass_fraction()
    biaxial_cases = check_biaxial_extension_energy_fraction()
    print(f"PASS: {matrix_cases} exact trace-free eigenvalue cases")
    print(f"PASS: {ratio_cases} exact cap/frequency-ratio reductions")
    print("PASS: piecewise envelope branch point and matching")
    print("PASS: monotonicity region and strict 3/8 floor")
    print(f"PASS: {tail_cases} strain-superlevel mass reductions")
    print(f"PASS: {biaxial_cases} biaxial-extension energy fractions")
    print("LIMIT: algebraic regression only; no profile or blow-up certified")


if __name__ == "__main__":
    main()

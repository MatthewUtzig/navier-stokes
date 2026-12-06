#!/usr/bin/env python3
"""Exact-rational checks for the scalar optimization in the L3 strain bound."""
from fractions import Fraction as F


def check_viscosity(nu: F) -> None:
    assert nu > 0
    r_star = F(1, 4) / nu
    # h(r)=nu*sqrt(r)+1/(4*sqrt(r)); h'(r) has sign 4*nu*r-1.
    assert 4 * nu * (r_star / 2) - 1 < 0
    assert 4 * nu * (2 * r_star) - 1 > 0
    assert 4 * nu * r_star - 1 == 0
    # At the minimizer, the two terms are equal and h(r*)^2 = nu.
    assert nu * nu * r_star == F(1, 16) / r_star
    assert nu * nu * r_star + F(1, 16) / r_star + nu / 2 == nu


def main() -> None:
    for nu in (F(1, 10), F(1, 3), F(2, 3), F(1), F(7, 4), F(10)):
        check_viscosity(nu)
    print("PASS: exact-rational L3 strain-bound minimization for 6 positive viscosities")


if __name__ == "__main__":
    main()

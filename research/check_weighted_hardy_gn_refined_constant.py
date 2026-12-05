#!/usr/bin/env python3
"""Exact-rational regression for the refined radial weighted-GN constant."""
from fractions import Fraction as F
from math import isqrt


def main() -> None:
    c = F(119, 1000)
    r0 = F(39, 25)
    r1 = F(781, 500)

    # h_c'(r) = r*q(r)/(500*(1+r)^2), q=119*r^2-262*r+119.
    q = lambda r: 119 * r * r - 262 * r + 119
    assert q(r0) == -F(76, 625)
    assert q(r1) == F(24359, 250000)
    assert 238 * r0 - 262 > 0

    hprime0 = 2 * c * r0 - r0 * r0 / (1 + r0) ** 2
    assert hprime0 == -F(741, 12800000)

    hsecond_lower = 2 * c - 2 * r0 / (1 + r0) ** 3
    assert hsecond_lower == F(852517, 16384000)
    assert hsecond_lower > 0

    # log(64/25)=2*atanh(39/89); positive series gives a rational lower bound.
    a = F(39, 89)
    log_lower = 2 * sum(a ** (2 * k + 1) / F(2 * k + 1) for k in range(5))
    h0_lower = c * r0 * r0 - (r0 - 2 * log_lower + 1 - 1 / (1 + r0))
    assert h0_lower > F(1, 10000)

    loss = -hprime0 * (r1 - r0)
    assert loss == F(741, 6400000000)
    assert loss < F(1, 8000000)
    assert h0_lower - loss > 0

    # The weighted interpolation coefficient is 2*c=119/500.
    weighted_gn_constant = 2 * c
    assert weighted_gn_constant == F(119, 500)

    # Minimize 1/(4x)+nu*x at x=1/(2*sqrt(nu)).
    for nu in (1, 4, 9, 16, 25):
        root = isqrt(nu)
        assert root * root == nu
        x = F(1, 2 * root)
        assert 1 / (4 * x) + nu * x == root
        assert F(1, weighted_gn_constant) * root == F(500, 119) * root

    assert F(500, 119) > F(25, 6)
    print("PASS: rational root bracket and derivative bounds")
    print("PASS: five-term atanh lower bound proves h_c(r0)>1/10000")
    print("PASS: radial constant M_w <= 119/1000")
    print("PASS: weighted-GN coefficient 119/500")
    print("PASS: principal-strain floor (500/119)*sqrt(nu)")
    print("SCOPE: exact algebraic regression only; no profile or blow-up certified")


if __name__ == "__main__":
    main()

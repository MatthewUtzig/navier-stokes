#!/usr/bin/env python3
"""Exact-rational regression for the outward Riesz-trace iteration."""
from fractions import Fraction as F


def outward_radius(lam, rho, n):
    lam, rho = F(lam), F(rho)
    if lam <= 1 or rho <= 0 or n < 0:
        raise ValueError("require lambda > 1, rho > 0, n >= 0")
    return rho * lam**n


def inverse_radius(lam, rho, n):
    lam, rho = F(lam), F(rho)
    if lam <= 1 or rho <= 0 or n < 0:
        raise ValueError("require lambda > 1, rho > 0, n >= 0")
    return rho * lam**(-n)


def partial_tail(lam, rho, n, last):
    lam, rho = F(lam), F(rho)
    if lam <= 1 or rho <= 0 or n < 0 or last < n:
        raise ValueError("invalid geometric-tail parameters")
    return sum((F(1, 1) / (rho * lam**j)
                for j in range(n, last + 1)), F(0))


def infinite_tail_bound(lam, rho, n):
    lam, rho = F(lam), F(rho)
    if lam <= 1 or rho <= 0 or n < 0:
        raise ValueError("invalid geometric-tail parameters")
    return F(1, 1) / (rho * lam**n) / (1 - F(1, 1) / lam)


def check_outward_sequence():
    for lam in (F(3, 2), F(5, 3), F(2), F(7, 4)):
        for rho in (F(2), F(5, 2), 2*lam):
            radii = [outward_radius(lam, rho, n) for n in range(12)]
            assert all(radii[n+1] > radii[n]
                       for n in range(len(radii)-1))
            inward = [inverse_radius(lam, rho, n) for n in range(12)]
            assert all(inward[n+1] < inward[n]
                       for n in range(len(inward)-1))


def check_geometric_tail():
    for lam in (F(3, 2), F(5, 3), F(2), F(7, 4)):
        for rho in (F(2), F(5, 2), 2*lam):
            for n in range(8):
                rn = outward_radius(lam, rho, n)
                bound = infinite_tail_bound(lam, rho, n)
                exact = lam / (lam - 1) / rn
                assert bound == exact
                for last in range(n, n + 25):
                    assert partial_tail(lam, rho, n, last) <= bound


def check_period_shift():
    for lam in (F(3, 2), F(5, 3), F(2)):
        for rho in (F(2), F(7, 3)):
            for n in range(10):
                assert outward_radius(lam, lam*rho, n) == (
                    outward_radius(lam, rho, n+1)
                )


def main():
    check_outward_sequence()
    check_geometric_tail()
    check_period_shift()
    print("PASS: outward radii lambda^n rho increase to infinity")
    print("PASS: inverse radii lambda^-n rho decrease to zero")
    print("PASS: exact geometric tail equals lambda/((lambda-1) r_n)")
    print("PASS: dilation by lambda shifts the limit sequence by one")
    print("SCOPE: exact iteration arithmetic only; analytic kernel bound is assumed")


if __name__ == "__main__":
    main()

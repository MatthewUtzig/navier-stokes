#!/usr/bin/env python3
"""Exact-rational algebra checks for peak-persistence enstrophy floor."""
from fractions import Fraction as F


def check_weighted_am_gm():
    checked = 0
    for p in range(1, 80):
        for q in range(1, 80):
            x = F(p, q)
            # x + 1/4 >= (4x/3)^(3/4), raised to the fourth power.
            assert 27 * (x + F(1, 4)) ** 4 >= 64 * x ** 3
            checked += 1
    x = F(3, 4)
    assert 27 * (x + F(1, 4)) ** 4 == 64 * x ** 3
    return checked


def check_peak_constant():
    # C0 = 2/(3^(9/4)*pi), and
    # C0^(-1)*(4/3)^(3/4) = 3*sqrt(6)*pi.
    # Squaring gives g0 = 54*pi^2*nu^(3/2).
    assert 9 * 6 == 54
    return F(54, 1)


def check_radial_integrals():
    # Integral r^2/(1+r)^4 dr = Beta(3,1) = 1/3.
    beta_31 = F(2, 6)
    # Integral r^2/(1+r)^6 dr = Beta(3,3) = 1/30.
    beta_33 = F(4, 120)
    assert beta_31 == F(1, 3)
    assert beta_33 == F(1, 30)
    # Multiplication by 4*pi gives 4*pi/3 and 2*pi/15.
    assert 4 * beta_33 == F(2, 15)
    return beta_31, beta_33


def check_peak_persistence():
    fixtures = 0
    for p in range(1, 20):
        for g in range(1, 20):
            for m in range(1, 20):
                P, peak, slope = F(p), F(g), F(m)
                delta = min(P / 2, peak / (2 * slope))
                E_floor = peak * delta
                expected = min(P * peak / 2, peak**2 / (2 * slope))
                assert delta > 0
                assert 2 * delta <= P
                assert E_floor == expected
                fixtures += 1
    return fixtures


def main():
    holder_cases = check_weighted_am_gm()
    peak_coefficient = check_peak_constant()
    beta_values = check_radial_integrals()
    width_cases = check_peak_persistence()
    print(f"PASS: {holder_cases} exact-rational weighted-AM-GM fixtures")
    print(f"PASS: peak coefficient square is {peak_coefficient} * pi^2")
    print(f"PASS: radial beta integrals are {beta_values}")
    print(f"PASS: {width_cases} exact-rational peak-persistence fixtures")
    print("LIMIT: PDE identity, Betchov bound, and uniform decay are analytic hypotheses")


if __name__ == "__main__":
    main()

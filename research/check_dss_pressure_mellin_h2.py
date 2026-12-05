#!/usr/bin/env python3
"""Exact-rational checks for uniform nonresonant pressure resolvent bounds."""
from fractions import Fraction as F


def check_mode_bounds(ell: int, x: F):
    if ell < 2 or x < 0:
        raise ValueError("require ell >= 2 and x = k^2 >= 0")
    a = ell - 1
    b = ell + 2
    lam = ell * (ell + 1)
    d2 = (a * a + x) * (b * b + x)
    ab = a * b

    # D >= ab + x.
    assert d2 >= (ab + x) ** 2

    # |P| <= 1/4 |f|.
    assert F(1, 16) * d2 >= 1

    # |d_xi P| <= 1/(2 ell + 1) |f| <= 1/5 |f|.
    assert x * (a + b) ** 2 <= d2

    # |d_xi^2 P| <= |f|.
    assert x * x <= d2

    # |Delta_S P| <= 3/2 |f|.
    assert 4 * lam * lam <= 9 * d2

    # |grad_S P| <= sqrt(6)/4 |f|.
    assert 8 * lam <= 3 * d2

    # (1 + k^2 + lambda) / D <= 7/4.
    assert 4 * (1 + x + lam) <= 7 * (ab + x)
    return True


def check_all_modes(max_ell=40):
    for ell in range(2, max_ell + 1):
        a = ell - 1
        b = ell + 2
        xs = (F(0), F(1, 100), F(1, 4), F(1), F(4),
              F(16), F(100), F(a * b))
        for x in xs:
            check_mode_bounds(ell, x)
    return True


def check_sharp_cases():
    # ell=2, k=0 saturates the L2 and spectral H2 constants.
    ell, x = 2, F(0)
    a, b, lam = ell - 1, ell + 2, ell * (ell + 1)
    d = F(a * b)
    assert F(1, 1) / d == F(1, 4)
    assert F(1 + x + lam, 1) / d == F(7, 4)

    # ell=2, k^2=(ell-1)(ell+2) saturates the xi-derivative constant 1/5.
    x = F(a * b)
    d2 = (a * a + x) * (b * b + x)
    assert x * (a + b) ** 2 == d2
    return True


def check_degree_one_flux_filter():
    # The nonzero-mode map H -> p has multiplier c/(3-ik).
    c = F(3, 7)
    for x in (F(0), F(1, 100), F(1), F(9), F(100)):
        assert c * c * (1 + x) <= c * c * (9 + x)
        assert c * c * 9 <= c * c * (9 + x)
    return True


def main():
    check_all_modes()
    check_sharp_cases()
    check_degree_one_flux_filter()
    print("PASS: exact-rational pressure resolvent bounds")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Exact-rational checks for the moment-based weighted Korn-Betchov closure."""
from fractions import Fraction as F
from math import isqrt


def ceil_fourth_root(n: int) -> int:
    k = isqrt(isqrt(n))
    while k**4 < n:
        k += 1
    while k and (k-1)**4 >= n:
        k -= 1
    return k


def upper_three_quarters(x: F, bits: int = 64) -> F:
    if x < 0:
        raise ValueError("x must be nonnegative")
    if x == 0:
        return F(0)
    p, q = x.numerator, x.denominator
    n4 = (p**3 * (1 << (4*bits)) + q**3 - 1) // q**3
    n = ceil_fourth_root(n4)
    out = F(n, 1 << bits)
    assert out**4 >= x**3
    return out


def moment_fmax_upper(alpha: F, nu: F, e_lo: F, e_hi: F,
                      kappa0: F, kappa1: F,
                      gamma_lo: F, residual_hi: F,
                      defect_hi: F, bits: int = 64):
    """Conservative Fmax upper bound from direct profile moment enclosures."""
    if not (0 < alpha < 1) or nu <= 0 or e_lo < 0 or e_hi < e_lo:
        raise ValueError("invalid alpha, viscosity, or enstrophy interval")
    if min(kappa0, kappa1, residual_hi, defect_hi) < 0:
        raise ValueError("moment bounds must be nonnegative")
    a_up = e_hi/2 + kappa0
    b_up = 2*kappa1 + alpha**2*e_hi/16 + alpha**2*kappa0/8
    # Use C_* <= 1/8, proved in the rational-beta note.
    c_up = F(1, 8)
    k_up = defect_hi - F(3, 4)*(gamma_lo - residual_hi)
    q_up = c_up**4 * a_up**3 / nu**4
    if q_up <= b_up:
        f_up = c_up*upper_three_quarters(a_up*b_up, bits) + k_up
        branch = "boundary"
    else:
        f_up = nu*q_up/4 + 3*nu*b_up/4 + k_up
        branch = "interior"
    return f_up, branch, q_up, b_up


def main():
    # Dyadic three-quarter-power enclosure.
    for x in (F(0), F(1, 16), F(1), F(16), F(81, 16), F(7, 3)):
        u = upper_three_quarters(x, bits=40)
        assert u**4 >= x**3

    # Interior optimizer, direct-moment inputs. These are hypothetical
    # enclosures, not data from the Alpoge-Buckmaster profile.
    fmax, branch, q, b = moment_fmax_upper(
        alpha=F(1, 100), nu=F(1), e_lo=F(1), e_hi=F(2),
        kappa0=F(1, 1000000), kappa1=F(1, 1000000),
        gamma_lo=F(1, 4), residual_hi=F(0),
        defect_hi=F(0)
    )
    assert branch == "interior"
    assert fmax < 0

    # Boundary optimizer branch.
    fmax2, branch2, q2, b2 = moment_fmax_upper(
        alpha=F(1, 10), nu=F(1), e_lo=F(0), e_hi=F(1, 1000),
        kappa0=F(0), kappa1=F(1),
        gamma_lo=F(0), residual_hi=F(0),
        defect_hi=F(0)
    )
    assert branch2 == "boundary"
    assert q2 <= b2

    # Invalid interval rejection.
    try:
        moment_fmax_upper(F(1, 2), F(1), F(2), F(1), F(0), F(0), F(0), F(0), F(0))
    except ValueError:
        pass
    else:
        raise AssertionError("reversed enstrophy interval accepted")

    print("PASS: dyadic three-quarter-power upper enclosures")
    print("PASS: direct-moment scalar closure, interior optimizer")
    print("PASS: direct-moment scalar closure, boundary optimizer")
    print("SCOPE: exact-rational regression only; no actual profile/certificate evaluated")


if __name__ == "__main__":
    main()

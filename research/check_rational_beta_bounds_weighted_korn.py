#!/usr/bin/env python3
"""Exact-rational evaluator for the weighted Korn profile-exclusion bound."""
from fractions import Fraction as F
from math import isqrt


def ceil_fourth_root(n: int) -> int:
    if n < 0:
        raise ValueError("negative fourth root")
    k = isqrt(isqrt(n))
    while k**4 < n:
        k += 1
    while k > 0 and (k-1)**4 >= n:
        k -= 1
    return k


def upper_three_quarters(x: F, bits: int = 64) -> F:
    """Return a dyadic q >= x^(3/4), using integer arithmetic only."""
    if x < 0:
        raise ValueError("x must be nonnegative")
    if x == 0:
        return F(0)
    p, q = x.numerator, x.denominator
    scale = 1 << (4*bits)
    n4_lower = (p**3 * scale + q**3 - 1) // q**3
    n = ceil_fourth_root(n4_lower)
    result = F(n, 1 << bits)
    assert result**4 >= x**3
    if n:
        assert F(n-1, 1 << bits)**4 < x**3
    return result


def beta_upper_0(alpha: F) -> F:
    return F(2)/(1-alpha) - F(1)/(3-alpha)


def beta_upper_1(alpha: F) -> F:
    return F(2)/(3-alpha) - F(1)/(5-alpha)


def kappa_upper(alpha: F, c_w: F, c_1: F):
    if not (0 < alpha < 1) or c_w < 0 or c_1 < 0:
        raise ValueError("require 0<alpha<1 and nonnegative tail constants")
    k0 = F(44, 7) * alpha * c_w**2 * beta_upper_0(alpha)
    k1 = F(44, 7) * alpha * c_1**2 * beta_upper_1(alpha)
    return k0, k1


def conservative_fmax(alpha: F, nu: F, c_w: F, c_1: F,
                      e_lo: F, e_hi: F, rho_hi: F, bits: int = 64):
    """Rational upper bound for F_max over an enstrophy interval."""
    if nu <= 0 or e_lo < 0 or e_hi < e_lo or rho_hi < 0:
        raise ValueError("invalid viscosity, enstrophy interval, or residual bound")
    k0, k1 = kappa_upper(alpha, c_w, c_1)
    a_up = e_hi/2 + k0
    b_up = 2*k1 + alpha**2*e_hi/16 + alpha**2*k0/8
    gamma = (1-alpha)/4 - 3*nu*alpha/2 - c_w*alpha/2
    e_coeff = 3*alpha*c_w/2 - 3*(gamma-rho_hi)/4
    k_up = 3*alpha*c_w*k0/2 + e_coeff*(e_hi if e_coeff >= 0 else e_lo)

    c_up = F(1, 8)
    q_up = c_up**4 * a_up**3 / nu**4
    if q_up <= b_up:
        f_up = c_up*upper_three_quarters(a_up*b_up, bits) + k_up
        branch = "boundary"
    else:
        f_up = nu*q_up/4 + 3*nu*b_up/4 + k_up
        branch = "interior"
    return {
        "fmax_upper": f_up,
        "branch": branch,
        "kappa0_upper": k0,
        "kappa1_upper": k1,
        "A_upper": a_up,
        "B_upper": b_up,
        "K_upper": k_up,
        "Q_upper": q_up,
    }


def main():
    # Beta majorants from sqrt(t) <= (1+t)/2.
    alpha = F(1, 4)
    assert beta_upper_0(alpha) == F(2)/(F(3, 4)) - F(1)/(F(11, 4))
    assert beta_upper_1(alpha) == F(2)/(F(11, 4)) - F(1)/(F(19, 4))
    assert beta_upper_0(alpha) > 0 and beta_upper_1(alpha) > 0

    # Archimedean pi bounds give C_* < 1/8.
    assert F(4, 19683) < F(1, 4096)
    assert F(22, 7) > F(3)

    # Exact dyadic upper bounds for x^(3/4).
    for x in (F(0), F(1, 16), F(1), F(16), F(81, 16), F(7, 3)):
        u = upper_three_quarters(x, bits=32)
        assert u**4 >= x**3

    # A rational illustrative exclusion: these are hypothetical certified
    # bounds, not data from the Alpoge-Buckmaster profile.
    result = conservative_fmax(
        alpha=F(1, 100), nu=F(1), c_w=F(1, 10), c_1=F(1, 10),
        e_lo=F(1), e_hi=F(2), rho_hi=F(0), bits=48
    )
    assert result["branch"] == "interior"
    assert result["fmax_upper"] < 0

    # The evaluator refuses invalid profile enclosures.
    try:
        conservative_fmax(F(0), F(1), F(1), F(1), F(1), F(2), F(0))
    except ValueError:
        pass
    else:
        raise AssertionError("alpha=0 should be rejected")

    print("PASS: rational beta-function majorants")
    print("PASS: C_* < 1/8 from 3 < pi < 22/7")
    print("PASS: dyadic upper bounds for three-quarter powers")
    print("PASS: conservative scalar exclusion evaluator")
    print("ILLUSTRATION: hypothetical rational enclosures give Fmax_upper < 0")
    print("SCOPE: no actual profile/certificate has been evaluated")


if __name__ == "__main__":
    main()

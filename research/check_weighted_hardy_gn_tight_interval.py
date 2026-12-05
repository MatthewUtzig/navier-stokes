#!/usr/bin/env python3
"""Exact-rational two-sided enclosure for M_w = sup_r r^-2 int_0^r s^2/(1+s)^2 ds."""
from fractions import Fraction as F


def log_bounds(r: F, terms: int = 20) -> tuple[F, F]:
    a = r / (r + 2)
    lower = 2 * sum(a ** (2 * k + 1) / F(2 * k + 1) for k in range(terms))
    tail = 2 * a ** (2 * terms + 1) / (F(2 * terms + 1) * (1 - a * a))
    return lower, lower + tail


def g_bounds(r: F) -> tuple[F, F]:
    log_lo, log_hi = log_bounds(r)
    base = 2 * r + 2 - F(2, 1 + r) - r**3 / (1 + r) ** 2
    return base - 4 * log_hi, base - 4 * log_lo


def main() -> None:
    # G'(r)=r^2(r-1)/(1+r)^3; G(1)<0 and G(r)->infinity.
    # Hence G has one zero r*>1, and F_w peaks there.
    log2_lower = 2 * (F(1, 3) + F(1, 81))
    assert log2_lower == F(56, 81) > F(11, 16)

    r_lo = F(156692416, 10**8)
    r_hi = F(156692417, 10**8)
    g_lo = g_bounds(r_lo)
    g_hi = g_bounds(r_hi)

    # Corrected exact-rational sign bracket for the unique maximizer.
    assert -F(8, 10**10) < g_lo[0] < g_lo[1] < -F(7, 10**10)
    assert F(7, 10**11) < g_hi[0] < g_hi[1] < F(9, 10**11)

    # Monotonicity of G on r>1 bounds |G| throughout the bracket.
    g_abs = max(-g_lo[0], g_hi[1])
    assert g_abs < F(8, 10**10)
    assert r_lo > F(3, 2)
    derivative_bound = g_abs / r_lo**3
    assert derivative_bound < F(1, 4 * 10**9)

    log_lo, log_hi = log_bounds(r_lo)
    j_lower = r_lo - 2 * log_hi + 1 - F(1, 1 + r_lo)
    j_upper = r_lo - 2 * log_lo + 1 - F(1, 1 + r_lo)
    f_lower = j_lower / r_lo**2
    f_upper = j_upper / r_lo**2

    lower_target = F(11890275173055, 10**14)
    upper_target = F(11890275173056, 10**14)
    assert f_lower > lower_target

    width = r_hi - r_lo
    assert width == F(1, 10**8)
    m_upper = f_upper + width * F(1, 4 * 10**9)
    assert m_upper < upper_target
    assert upper_target < F(118903, 10**6)

    # The previous provisional upper endpoint was below the true lower bound.
    old_upper = F(1189027511, 10**10)
    assert old_upper < lower_target

    # Reciprocal strain floor uses the upper endpoint for 2*M_w.
    gamma_upper = 2 * upper_target
    floor = 1 / gamma_upper
    assert floor == F(50_000_000_000_000, 11890275173056)
    assert floor > F(500_000, 118903)

    print("PASS: exact 20-term atanh enclosures for G at both endpoints")
    print("PASS: unique maximizer bracket and derivative bound")
    print("PASS: corrected M_w interval (11890275173055, 11890275173056)/10^14")
    print("PASS: corrected reciprocal strain floor 50000000000000/11890275173056 * sqrt(nu)")
    print("PASS: regression detects the previous invalid upper endpoint")
    print("SCOPE: one-dimensional constant certificate only; no NS profile or blow-up certified")


if __name__ == "__main__":
    main()

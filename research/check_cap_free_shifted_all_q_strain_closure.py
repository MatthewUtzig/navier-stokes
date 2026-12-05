#!/usr/bin/env python3
"""Exact-rational checks for the cap-free shifted all-q closure."""
from fractions import Fraction as F
from math import isqrt

A2 = F(2, 3)

def sqrt_interval(x: F, scale: int = 10**24):
    n = (x.numerator * scale * scale) // x.denominator
    k = isqrt(n)
    lo, hi = F(k, scale), F(k + 1, scale)
    assert lo * lo <= x <= hi * hi
    return lo, hi

def u_interval(q: F, theta: F):
    disc = theta * theta + q * (q + 2) * A2
    slo, shi = sqrt_interval(disc)
    lo = (slo - (q + 1) * theta) / (q + 2)
    hi = (shi - (q + 1) * theta) / (q + 2)
    poly = lambda u: (q + 2) * u*u + 2 * (q + 1) * theta*u + q*theta*theta - q*A2
    assert lo > 0 and poly(lo) <= 0 <= poly(hi)
    assert (hi + theta) ** 2 < A2
    return lo, hi

def alpha_upper(q: int, theta: F):
    lo, hi = u_interval(F(q), theta)
    return 2 * hi**q * (1 - (lo + theta)**2 / A2)

def cmat(q: int):
    return F(4, q + 2) * F(2*q, 3*(q+2))**q if q % 2 == 0 else None

def check():
    for theta in (F(1,10), F(1,4), F(1,2)):
        for q in (1,2,3,4):
            assert alpha_upper(q, theta)**2 < F(16,(q+2)**2) * F(2*q,3*(q+2))**q

    # q=2, c=1/4, R=3: exact shifted-plus-tail bound beats C_mat U_2
    theta = F(1,12)
    alpha_hi = alpha_upper(2, theta)
    C2 = F(1,3)
    assert alpha_hi + C2/F(9) < C2

    # u0=sqrt(1/3) is rigorously bracketed by 57/100 and 58/100.
    assert F(57,100)**2 < F(1,3) < F(58,100)**2
    q, c, R = F(2), F(1,4), F(3)
    assert R > q*c/F(57,100)
    assert R**(3-q) > 2*F(58,100)/(q*c)  # U_6/U_q = 1 example

    # At zero shift, the squared coefficient is exactly C_mat(q)^2.
    for q in (1,2,3,4):
        u2 = A2 * F(q,q+2)
        alpha0_sq = F(16,(q+2)**2) * u2**q
        cmat_sq = F(16,(q+2)**2) * F(2*q,3*(q+2))**q
        assert alpha0_sq == cmat_sq

    print("PASS: exact shifted pointwise optimizer and strict coefficient reduction")
    print("PASS: q=2, R=3 tail split beats the unshifted upper bound")
    print("PASS: sufficient R conditions are rationally verified")
    print("PASS: zero-shift limit recovers the all-q matrix constant")
    print("SCOPE: algebraic/profile inequality only; no blow-up certified")

if __name__ == "__main__":
    check()

#!/usr/bin/env python3
"""Exact-rational verification of the discrete Floquet derivative maximizer."""
from fractions import Fraction as Q


def floor_q(x: Q) -> int:
    return x.numerator // x.denominator


def ceil_q(x: Q) -> int:
    return -floor_q(-x)


def ratio2(lam: Q, omega: Q, kappa: Q, m: int) -> Q:
    den = lam * lam + (m * omega + kappa) ** 2
    if den == 0:
        raise ZeroDivisionError("Floquet resonance: positive gap fails")
    return (m * omega) ** 2 / den


def candidate_max2(lam: Q, omega: Q, kappa: Q) -> Q:
    if lam != 0:
        if kappa == 0:
            return Q(1)
        xstar = -(lam * lam + kappa * kappa) / kappa
        q = xstar / omega
    else:
        q = -kappa / omega
        if q.denominator == 1:
            raise ZeroDivisionError("Floquet resonance: positive gap fails")
    return max(Q(1), ratio2(lam, omega, kappa, floor_q(q)),
               ratio2(lam, omega, kappa, ceil_q(q)))


cases = [
    (Q(2, 3), Q(5, 7), Q(1, 4)),
    (Q(1, 5), Q(3, 8), Q(-7, 9)),
    (Q(-4, 5), Q(7, 6), Q(-2, 7)),
    (Q(0), Q(3, 5), Q(1, 7)),
    (Q(0), Q(5, 6), Q(-4, 11)),
    (Q(3, 4), Q(2, 3), Q(0)),
]
for lam, omega, kappa in cases:
    exact = candidate_max2(lam, omega, kappa)
    brute = max([Q(1)] + [ratio2(lam, omega, kappa, m)
                          for m in range(-200, 201)])
    assert exact == brute, (lam, omega, kappa, exact, brute)
print("PASS: exact discrete maximizer agrees with 401-mode rational sweep")
print("PASS: lambda=0 nonresonant cases handled by adjacent-to-pole modes")
print("PASS: kappa=0 case has exact operator norm 1")
print("LIMIT: finite tests verify the algebraic maximizer, not a PDE profile")

# Norm 1 need not be attained: for kappa=0 and lambda!=0, every finite
# Fourier multiplier is strictly below 1, while the sequence tends to 1.
lam, omega, kappa = Q(3, 4), Q(2, 3), Q(0)
assert all(ratio2(lam, omega, kappa, m) < 1 for m in range(-100, 101))
assert candidate_max2(lam, omega, kappa) == 1
assert ratio2(lam, omega, kappa, 10000) > ratio2(lam, omega, kappa, 100)
print("PASS: norm-one nonattainment case is distinguished from a maximizing mode")

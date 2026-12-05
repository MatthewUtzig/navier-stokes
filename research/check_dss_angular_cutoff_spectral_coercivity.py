#!/usr/bin/env python3
"""Exact rational regression for DSS angular cutoff spectral coercivity.

This verifies the scalar spectral weights and sharp band-limited bounds.
It does not verify profile hypotheses or a Navier--Stokes blow-up theorem.
"""
from fractions import Fraction

LOW = Fraction(10, 7)
HIGH = Fraction(150, 7)

def weight(ell: int) -> Fraction:
    if ell < 1:
        raise ValueError("mean-zero spherical harmonics have ell >= 1")
    lam = ell * (ell + 1)
    return Fraction(40, lam) + LOW

assert weight(1) == HIGH
assert weight(1) == LOW + Fraction(40, 2)
for ell in range(1, 501):
    assert LOW < weight(ell) <= HIGH
    assert weight(ell + 1) < weight(ell)

for N in (1, 2, 3, 10, 100, 500):
    band_min = LOW + Fraction(40, N * (N + 1))
    assert weight(N) == band_min
    assert all(weight(ell) >= band_min for ell in range(1, N + 1))
    assert weight(1) == HIGH

print("PASS: exact spectral weight is 40/[ell(ell+1)] + 10/7")
print("PASS: sharp degree-one upper bound 150/7")
print("PASS: sharp bandlimit-N lower bound 10/7 + 40/[N(N+1)]")
print("PASS: monotonicity and universal bounds for ell=1..500")
print("LIMIT: scalar algebra only; no profile, cutoff PDE, or stability theorem verified")

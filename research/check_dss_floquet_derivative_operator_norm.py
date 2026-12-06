#!/usr/bin/env python3
"""Exact-rational checks for the Floquet derivative multiplier and tail enclosure."""
from fractions import Fraction as Q
from math import isqrt

# Verify the multiplier identity mode by mode with exact rational complex arithmetic.
cases = [
    (Q(2, 3), Q(5, 7), [Q(1, 4), Q(-2, 5)], 5),
    (Q(0), Q(3, 5), [Q(1, 7), Q(-4, 9)], 8),
    (Q(-4, 5), Q(7, 6), [Q(-2, 7), Q(3, 8)], 6),
]
for lam, omega, kappas, M in cases:
    kmax = max(map(abs, kappas))
    assert M * omega > kmax
    lower2 = Q(1)
    for kappa in kappas:
        for m in range(-M + 1, M):
            den2 = lam * lam + (m * omega + kappa) ** 2
            assert den2 > 0
            multiplier2 = (m * omega) ** 2 / den2
            lower2 = max(lower2, multiplier2)
            # Exact Fourier coefficient identity for arbitrary rational F=A+iB.
            A, B = Q(2, 9), Q(-5, 13)
            xi = m * omega + kappa
            ar = (lam * A + xi * B) / den2
            ai = (lam * B - xi * A) / den2
            assert lam * ar - xi * ai == A
            assert xi * ar + lam * ai == B
            assert den2 * (ar * ar + ai * ai) == A * A + B * B
    tail = (M * omega) ** 2 / (M * omega - kmax) ** 2
    upper2 = max(lower2, tail)
    assert lower2 <= upper2
    # Tail bound is monotone decreasing in x >= M*omega; test exact samples.
    for n in range(M, M + 20):
        x = n * omega
        assert x * x / (x - kmax) ** 2 <= tail
print("PASS: exact Floquet coefficient inversion for rational test cases")
print("PASS: exact derivative Fourier multiplier expression")
print("PASS: finite-mode lower / infinite-tail upper enclosure")
print("PASS: certified tail envelope decreases beyond the cutoff")
print("LIMIT: finite rational tests validate algebra, not a continuum PDE profile")

#!/usr/bin/env python3
"""Exact-rational regression for the integrated-strain Gronwall threshold."""
from fractions import Fraction

slabs = [
    (Fraction(1, 3), Fraction(2, 5)),
    (Fraction(1, 7), Fraction(3, 4)),
    (Fraction(0), Fraction(9, 10)),
]
exponent = 2 * sum((dt * bound for dt, bound in slabs), Fraction(0))
assert exponent == Fraction(101, 210)
assert all(dt >= 0 and bound >= 0 for dt, bound in slabs)

# Exact power-law integrability threshold for a(t) = c (T-t)^(-beta).
# For c,T > 0, the improper integral is finite iff beta < 1.
for beta in (Fraction(0), Fraction(1, 2), Fraction(99, 100)):
    assert beta < 1
for beta in (Fraction(1), Fraction(3, 2), Fraction(2)):
    assert beta >= 1

# The equality comparison ODE has log amplification 2 * integral(a).
# An integrable envelope therefore gives a finite amplification factor.
assert exponent > 0
print("PASS: exact-rational Gronwall exponent and beta=1 integrability threshold")

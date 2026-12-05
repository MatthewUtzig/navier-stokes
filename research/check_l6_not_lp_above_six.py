#!/usr/bin/env python3
"""Exact exponent check for L6-small/Lp-large concentrating bumps."""
from fractions import Fraction as F

for p in (F(7), F(8), F(10), F(12), F(20)):
    gap = F(1, 2) - F(3, 1) / p
    assert gap > 0, (p, gap)
    delta = gap / 2
    exponent_l6 = delta
    exponent_lp = -F(1, 2) + delta + F(3, 1) / p
    assert exponent_l6 > 0, (p, exponent_l6)
    assert exponent_lp < 0, (p, exponent_lp)
    print(f"PASS p={p}: L6 exponent={exponent_l6}, Lp exponent={exponent_lp}")

assert F(1, 2) - F(3, 6) == 0
print("PASS p=6 is the exact embedding threshold")
print("SCOPE: functional-analytic transfer obstruction only; not an NS counterexample")

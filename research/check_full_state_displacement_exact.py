#!/usr/bin/env python3
"""Exact rational regression checks for the full-state displacement note."""
from fractions import Fraction as Q
from math import factorial

def moment(n: int) -> Q:
    return Q(factorial(n), 2 ** (n + 1))

# Integral x(x - 9/4)^2 exp(-2x) dx.
i1 = moment(3) - Q(9, 2) * moment(2) + Q(81, 16) * moment(1)
# Integral x/16 exp(-2x) dx.
i2 = moment(1) / 16

assert i1 == Q(33, 64), i1
assert i2 == Q(1, 64), i2
assert (i2 / i1) == Q(1, 33)

# Taylor remainder: on [0, 2 delta], M2*s/2 <= M2*delta.
# The sufficient condition M2*delta <= c/2 is equivalent to 2*M2*delta <= c.
c, M2, delta = Q(3), Q(2), Q(3, 4)
assert 2 * M2 * delta <= c
# A counterexample to the weaker claimed condition M2*delta <= c:
c, M2, delta = Q(1), Q(1), Q(3, 4)
assert M2 * delta <= c
assert not (2 * M2 * delta <= c)

print("PASS: exact moments 33/64 and 1/64")
print("PASS: squared leading-norm ratio 1/33")
print("PASS: Taylor threshold 2*M2*delta <= c")
print("PASS: weaker threshold is not sufficient")

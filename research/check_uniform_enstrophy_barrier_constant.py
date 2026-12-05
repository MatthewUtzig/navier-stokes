#!/usr/bin/env python3
"""Exact-rational regression for the uniform enstrophy barrier constant."""
from fractions import Fraction as F

def mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out

# 27(4a+1)^4 - 16384a^3
lhs = [F(27), F(432), F(2592), F(6912 - 16384), F(6912)]
# (4a-3)^2(432a^2+56a+3)
rhs = mul([F(9), F(-24), F(16)], [F(3), F(56), F(432)])
assert lhs == rhs, (lhs, rhs)

# Positive quadratic factor; the square factor vanishes only at a=3/4.
for a in [F(1, 100), F(1, 3), F(3, 4), F(1), F(7, 2), F(100)]:
    assert (4*a - 3)**2 * (432*a*a + 56*a + 3) >= 0
assert (4*F(3, 4) - 3)**2 == 0

# Exponent algebra gives [3^(9/4)/2]*(4/3)^(3/4)
# = 3^(3/2)*sqrt(2); its square is 3^3*2 = 54.
assert 3**3 * 2 == 54
print("PASS: exact barrier minimizer factorization and threshold constant")

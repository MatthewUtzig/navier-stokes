#!/usr/bin/env python3
"""Exact scaling audit for a proposed L3-to-enstrophy estimate.

Checks parabolic scaling exponents and a rational algebraic witness.
It does not construct a seed or solve Navier--Stokes.
"""
from fractions import Fraction as F

# u_lambda(x,t) = lambda*u(lambda*x,lambda^2*t), in three dimensions.
assert F(1) - F(3, 3) == 0          # L3 exponent
assert F(4) - F(3) == 1             # enstrophy exponent
assert F(6) - F(3) == 3             # dissipation exponent
assert F(6) - F(3) == 3             # stretching exponent
assert F(1) - F(3) == F(-2)         # M^2 E term after division by lambda^3

nu = F(1)
M0, E0, D0, S0 = F(1), F(1), F(1), F(1)
a, lam = F(2), F(4)
lhs = a * abs(S0)
rhs = (a*a*M0*M0*E0)/(4*nu*lam*lam) + nu*D0/F(2)
assert a * abs(S0) > nu * D0/F(2)
assert lhs == F(2)
assert rhs == F(9, 16)
assert lhs > rhs

print("PASS: exact parabolic exponents and scaled contradiction algebra")
print("LIMIT: analytic seed construction is not checked by this script")

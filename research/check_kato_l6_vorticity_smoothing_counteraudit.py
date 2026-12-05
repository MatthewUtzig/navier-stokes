#!/usr/bin/env python3
"""Exact scaling audit for the proposed L3-to-enstrophy estimate.

The script checks parabolic scaling exponents and one rational witness
for the algebraic contradiction after choosing a nonzero-stretching seed.
It does not construct the seed or solve Navier--Stokes.
"""
from fractions import Fraction as F

# u_lambda(x,t) = lambda*u(lambda*x,lambda^2*t), in three dimensions.
# L3 is invariant; enstrophy, dissipation, and stretching scale as
# lambda, lambda^3, and lambda^3, respectively.
assert F(1) - F(3, 3) == 0          # L3 scaling exponent: 1 - 3/3 = 0
assert F(4) - F(3) == 1             # omega^2 dx: 4 - 3 = 1
assert F(6) - F(3) == 3             # |grad omega|^2 dx: 6 - 3 = 3
assert F(6) - F(3) == 3             # omega.S.omega dx: 4 + 2 - 3 = 3
assert F(1) - F(3) == F(-2)         # M^2 E term after division by lambda^3

# After division by lambda^3, M^2 E/(4 nu) decays like lambda^-2,
# while nu D/2 is invariant.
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
print("LIMIT: seed construction is analytic in the note; no PDE solution computed")

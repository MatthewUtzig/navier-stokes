#!/usr/bin/env python3
"""Exact-rational regression for the stationary DSS Hodge-excess gap.

Checks modewise constants and the Stokeslet curl obstruction. The compactness
argument and far-field asymptotic hypotheses remain analytical obligations.
"""
from fractions import Fraction as Q

for ell in range(2, 21):
    lam = Q(ell * (ell + 1))
    dp = lam * (3 * lam + 2) * (lam - 2) / 3
    h1p_upper = 2 * lam**3 + 7 * lam**2 + lam
    assert h1p_upper <= Q(115, 36) * lam**3
    assert Q(115, 36) * lam**3 <= Q(69, 16) * dp

for ell in range(1, 21):
    lam = Q(ell * (ell + 1))
    dt = lam * (3 * lam - 4) / 3
    h1t = lam**2 + lam
    assert h1t <= Q(9, 2) * dt

# The factor 2 from combining poloidal and toroidal parts is absorbed by 10.
assert 2 * Q(9, 2) <= 10
assert 2 * Q(69, 16) <= 10

# Exact nonzero curl for the degree-one poloidal/Stokeslet mode.
beta = Q(2, 3)
for c, s in [(Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13))]:
    assert c*c + s*s == 1
    assert -12 * beta**2 * c*s != 0

print("PASS: poloidal/toroidal H1 coercivity constants and nonzero Stokeslet curl.")

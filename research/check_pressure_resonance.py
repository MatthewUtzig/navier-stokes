#!/usr/bin/env python3
"""Exact integer checks for the l=1 pressure resonance in 3D."""
from fractions import Fraction

eigenvalues = {ell: ell * (ell + 1) - 2 for ell in range(9)}
assert eigenvalues[1] == 0
assert all(value != 0 for ell, value in eigenvalues.items() if ell != 1)

# For r^lambda Y_l, Delta = [lambda(lambda+1)-l(l+1)] r^(lambda-2)Y_l.
# Differentiate in lambda to obtain the log-r identity at lambda=-2,l=1.
lam = Fraction(-2)
ell = 1
base = lam * (lam + 1) - ell * (ell + 1)
derivative = 2 * lam + 1
assert base == 0
assert derivative == -3
assert -derivative == 3  # coefficient in -Delta(r^-2 log(r) Y_1)

print("operator eigenvalues:", eigenvalues)
print("l=1 resonance verified; -Delta(r^-2 log(r)Y_1)=3 r^-4 Y_1")

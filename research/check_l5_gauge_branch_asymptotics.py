#!/usr/bin/env python3
"""Exact-rational leading Laurent coefficients for the L5 pressure gauge.

This supplements check_axisymmetric_swirl_l5_pressure.py.  It verifies the
small-b asymptotics of the two roots of the L3 compatibility polynomial and
the resulting leading 1/b coefficients in the L5 gauge h.  No floating point
or CAS is used.
"""
from fractions import Fraction as F

# For g=1, the compatibility polynomial is
# 25*b*alpha**2 + 168*alpha + 135*b - 279*b**3 = 0.
#
# Write alpha_+(b) = A1*b + O(b**3), alpha_-(b) = M_(-1)/b + O(b).
# Substitution gives A1=-45/56 and M_(-1)=-168/25.
A1 = F(-45, 56)
M_MINUS1 = F(-168, 25)
assert 168 * A1 + 135 == 0
assert 25 * M_MINUS1**2 + 168 * M_MINUS1 == 0

# The degree-five gauge is
# h = (148 alpha^2 - 11128 alpha*b - 14417 b^2 + 559)/(39 alpha).
# On the finite branch alpha=A1*b+O(b^3), so b*h -> 559/(39*A1).
finite_branch_bh = F(559, 1) / (39 * A1)
assert finite_branch_bh == F(-2408, 135)

# On the singular branch alpha=M/b+O(b), the alpha^2 term dominates:
# b*h -> 148*M/39.
singular_branch_bh = F(148, 1) * M_MINUS1 / 39
assert singular_branch_bh == F(-8288, 325)

# Both branches therefore force |h| ~ c/|b| with c>0.  The L3-compatible
# branch approaching pure swirl does not have a bounded degree-one pressure
# gauge at this next order.
assert finite_branch_bh != 0 and singular_branch_bh != 0
print("PASS: L3 finite-branch coefficient alpha_+/b = -45/56")
print("PASS: L3 singular-branch coefficient b*alpha_- = -168/25")
print(f"PASS: finite-branch L5 gauge coefficient b*h -> {finite_branch_bh}")
print(f"PASS: singular-branch L5 gauge coefficient b*h -> {singular_branch_bh}")
print("CONCLUSION: neither L3 root branch admits bounded h as b -> 0")
print("SCOPE: formal axisymmetric asymptotic compatibility only; not a profile or blow-up theorem")

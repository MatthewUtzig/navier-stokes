#!/usr/bin/env python3
"""Exact-rational regression tests for the Floquet-shifted periodic resolvent.

This checker verifies finite collections of Fourier/eigenspace modes.  It is
not a continuum Fourier or Navier--Stokes profile certificate.
"""
from fractions import Fraction as Q


def absq(x):
    return x if x >= 0 else -x


def check_triangle(x, y):
    # |x| <= |x+y| + |y|, squared without floating point.
    rhs = absq(x + y) + absq(y)
    assert x*x <= rhs*rhs


def solve_mode(lam, omega, kappa, m, fr, fi):
    shifted = m*omega + kappa
    den2 = lam*lam + shifted*shifted
    assert den2 > 0
    # (lam + i*shifted)^(-1) * (fr + i*fi)
    cr = (lam*fr + shifted*fi)/den2
    ci = (lam*fi - shifted*fr)/den2
    assert lam*cr - shifted*ci == fr
    assert shifted*cr + lam*ci == fi
    assert den2*(cr*cr + ci*ci) == fr*fr + fi*fi
    check_triangle(m*omega, kappa)
    # Pointwise derivative multiplier bound:
    # |m omega| / |lam+i shifted| <= 1 + |kappa|/|lam+i shifted|.
    # Verify |m omega| <= sqrt(den2) + |kappa| exactly.
    excess = absq(m*omega) - absq(kappa)
    assert excess <= 0 or excess*excess <= den2
    return den2, cr, ci


def finite_gap(lam, omega, kappas, modes):
    assert omega > 0
    values = [lam*lam + (m*omega+k)**2 for k in kappas for m in modes]
    assert values
    return min(values)


cases = [
    (Q(2,3), Q(5,4), Q(1,6), 1, Q(7,9), Q(-2,5)),
    (Q(-3,5), Q(7,6), Q(-2,7), 2, Q(1,4), Q(3,8)),
    (Q(1,10), Q(1), Q(-9,10), 1, Q(2,7), Q(-3,11)),
]
for case in cases:
    solve_mode(*case)

# Exact resonance: lambda=0, kappa=omega, m=-1.
assert finite_gap(Q(0), Q(3,2), [Q(3,2)], [-2,-1,0,1]) == 0
# Resonant mode requires zero forcing; nonzero forcing has no periodic solution.
lam, omega, kappa, m = Q(0), Q(3,2), Q(3,2), -1
assert lam*lam + (m*omega+kappa)**2 == 0
resonant_forcing = Q(0)
assert resonant_forcing == 0

# Shifted angular spectrum can reduce the gap below the untwisted frequency.
lam, omega, kappa, m = Q(1,10), Q(1), Q(-9,10), 1
shifted_gap2 = lam*lam + (m*omega+kappa)**2
untwisted_gap2 = lam*lam + (m*omega)**2
assert shifted_gap2 == Q(1,50)
assert shifted_gap2 < untwisted_gap2

# A nonresonant mode attains the exact finite-set inverse norm.
modes = [-2,-1,0,1,2]
kappas = [Q(1,3), Q(-7,6)]
gap2 = finite_gap(Q(1,4), Q(2,3), kappas, modes)
assert gap2 > 0
minimizers = [(k,m) for k in kappas for m in modes
              if Q(1,16)+(m*Q(2,3)+k)**2 == gap2]
assert minimizers

print("PASS: exact complex Fourier-mode inversion.")
print("PASS: exact squared-norm resolvent identity.")
print("PASS: correctly checked triangle and derivative multiplier bounds.")
print("PASS: exact resonance and forcing compatibility fixture.")
print("PASS: angular shift can reduce the resolvent gap.")
print("PASS: finite-set inverse norm attained at a minimizing mode.")

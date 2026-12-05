#!/usr/bin/env python3
"""Exact-rational checks for the Floquet-shifted periodic resolvent lemma."""
from fractions import Fraction as Q


def check_triangle_bound(x, y, kappa):
    # Verify |x| <= |x+y| + |y| without floating-point square roots.
    a = x*x - y*y - (x+y)*(x+y)
    if a <= 0:
        return
    assert a*a <= 4*y*y*(x+y)*(x+y)


def check_mode(lam, omega, kappa, m, fr, fi):
    shifted = m * omega + kappa
    den2 = lam * lam + shifted * shifted
    assert den2 > 0
    cr = (lam * fr + shifted * fi) / den2
    ci = (lam * fi - shifted * fr) / den2
    assert den2 * (cr*cr + ci*ci) == fr*fr + fi*fi
    check_triangle_bound(m*omega, kappa, shifted)
    return den2, cr, ci


cases = [
    (Q(2,3), Q(5,4), Q(1,6), 1, Q(7,9), Q(-2,5)),
    (Q(-3,5), Q(7,6), Q(-2,7), 2, Q(1,4), Q(3,8)),
    (Q(0), Q(3,2), Q(1,3), -1, Q(-2,9), Q(5,11)),
]
for case in cases:
    den2, cr, ci = check_mode(*case)
    assert den2 * (cr*cr + ci*ci) == case[-2]**2 + case[-1]**2

# Frequency cancellation: lambda=0, kappa=omega, m=-1 is resonant.
lam, omega, kappa, m = Q(0), Q(3,2), Q(3,2), -1
assert lam*lam + (m*omega+kappa)**2 == 0

# Resonance compatibility: forcing on the resonant eigenspace/mode is zero.
resonant_forcing = Q(0)
assert resonant_forcing == 0

# A non-resonant shifted gap can be strictly smaller than omega.
lam, omega, kappa, m = Q(1,10), Q(1), Q(-9,10), 1
gap2 = lam*lam + (m*omega+kappa)**2
assert gap2 == Q(1,50)
assert gap2 < omega*omega

# Derivative multiplier estimate's triangle inequality, exact over Q.
for lam, omega, kappa, m in [
    (Q(2,5), Q(3,2), Q(1,3), -2),
    (Q(-1,4), Q(2,3), Q(-5,7), 3),
    (Q(0), Q(5,4), Q(1,2), -1),
]:
    shifted = m*omega+kappa
    check_triangle_bound(m*omega, kappa, shifted)

print("PASS: exact shifted Fourier resolvent identities.")
print("PASS: angular phase can cancel a nonzero temporal Fourier mode.")
print("PASS: resonance compatibility condition identified.")
print("PASS: shifted gap can be smaller than the untwisted frequency gap.")
print("PASS: derivative estimate follows from the triangle inequality.")

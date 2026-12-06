#!/usr/bin/env python3
"""Exact-rational evaluation of the infinite temporal-mode Floquet gap."""
from fractions import Fraction as Q


def absq(x):
    return x if x >= 0 else -x


def nearest_lattice_distance(kappa, omega):
    """Return min_{m in Z} |kappa + m*omega| exactly, for omega>0."""
    assert omega > 0
    q = -kappa / omega
    n = q.numerator // q.denominator
    return min(absq(kappa+n*omega), absq(kappa+(n+1)*omega))


def floquet_gap_squared(lam, omega, kappas):
    """Exact delta^2 = lambda^2 + min_j dist(kappa_j, omega Z)^2."""
    assert omega > 0 and kappas
    return lam*lam + min(nearest_lattice_distance(k, omega)**2
                         for k in kappas)


# Generic nearest-integer cases, including negative and half-integer ties.
assert nearest_lattice_distance(Q(7,5), Q(2,3)) == Q(1,15)
assert nearest_lattice_distance(Q(-7,5), Q(2,3)) == Q(1,15)
assert nearest_lattice_distance(Q(1,2), Q(1)) == Q(1,2)
assert nearest_lattice_distance(Q(-1,2), Q(1)) == Q(1,2)

# Integer shifts of kappa by omega leave the gap unchanged.
for k in [Q(-11,7), Q(-1,3), Q(0), Q(2,5), Q(13,8)]:
    w = Q(5,6)
    d = nearest_lattice_distance(k, w)
    for n in range(-9,10):
        assert nearest_lattice_distance(k+n*w, w) == d

# Compare the closed formula with a broad brute-force integer window.
for lam, w, kappas in [
    (Q(1,7), Q(3,5), [Q(7,9), Q(-4,11)]),
    (Q(0), Q(7,4), [Q(13,8), Q(-19,6), Q(2,9)]),
    (Q(5,12), Q(2,7), [Q(-101,13), Q(89,17)]),
]:
    exact = floquet_gap_squared(lam, w, kappas)
    brute = min(lam*lam+(m*w+k)**2
                for k in kappas for m in range(-200,201))
    assert exact == brute

# Exact resonance iff lambda=0 and at least one kappa lies in omega Z.
assert floquet_gap_squared(Q(0), Q(3,2), [Q(3), Q(1,3)]) == 0
assert floquet_gap_squared(Q(1,9), Q(3,2), [Q(3)]) == Q(1,81)

print("PASS: exact nearest-lattice formula for infinite Fourier indices.")
print("PASS: negative frequencies and half-integer ties.")
print("PASS: invariance under integer Floquet-frequency shifts.")
print("PASS: closed formula agrees with broad exact brute-force windows.")
print("PASS: exact resonance characterization.")

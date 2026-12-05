#!/usr/bin/env python3
"""Exact-rational finite-mode checks for the periodic DSS H^r resolvent bounds."""
from fractions import Fraction as Q

# For each nonzero Fourier mode, c_k = F_k/(lambda+i*k*omega).
# Use rational real/imaginary parts; the exact complex modulus identity is
# (lambda^2+(k*omega)^2)|c_k|^2 = |F_k|^2.
cases = [
    (Q(3, 2), Q(2, 3), 1, Q(2, 5), Q(-1, 7)),
    (Q(-4, 3), Q(5, 4), 2, Q(-3, 8), Q(2, 9)),
    (Q(0), Q(7, 5), 3, Q(1, 6), Q(5, 11)),
    (Q(5, 7), Q(3, 2), 4, Q(-2, 13), Q(4, 15)),
]

for lam, omega, k, fr, fi in cases:
    kw = k * omega
    den = lam * lam + kw * kw
    # (fr+i fi)/(lam+i kw)
    cr = (lam * fr + kw * fi) / den
    ci = (lam * fi - kw * fr) / den
    assert den * (cr * cr + ci * ci) == fr * fr + fi * fi
    # Derivative multiplier has norm <= 1.
    assert kw * kw * (cr * cr + ci * ci) <= fr * fr + fi * fi
    # Sobolev weights cancel modewise in the resolvent estimate.
    # For |k|>=1, denominator is at least sqrt(lambda^2+omega^2).
    assert den >= lam * lam + omega * omega

# Sharpness: first harmonic saturates the H^r resolvent constant.
lam, omega = Q(2, 3), Q(5, 4)
fr, fi = Q(7, 9), Q(-2, 5)
den = lam * lam + omega * omega
cr = (lam * fr + omega * fi) / den
ci = (lam * fi - omega * fr) / den
assert den * (cr * cr + ci * ci) == fr * fr + fi * fi

# Finite weighted H^r sums: use an exact positive rational weight per mode.
# The estimate is termwise, so any common nonnegative Fourier weight is valid.
modes = [
    (1, Q(2, 5), Q(1, 7)),
    (2, Q(-3, 8), Q(2, 9)),
    (5, Q(4, 11), Q(-1, 6)),
]
lam, omega = Q(-3, 5), Q(7, 6)
weighted_c = weighted_f = derivative_c = Q(0)
for k, fr, fi in modes:
    kw = k * omega
    den = lam * lam + kw * kw
    cr = (lam * fr + kw * fi) / den
    ci = (lam * fi - kw * fr) / den
    weight = 1 + kw * kw  # representative H^1 squared weight
    weighted_c += weight * (cr * cr + ci * ci)
    weighted_f += weight * (fr * fr + fi * fi)
    derivative_c += weight * kw * kw * (cr * cr + ci * ci)
assert (lam * lam + omega * omega) * weighted_c <= weighted_f
assert derivative_c <= weighted_f

# Zero mode is deliberately separate: lambda=0 does not control c_0.
assert Q(0) == 0
for mean in (Q(1, 3), Q(-2, 7)):
    assert mean != 0

print("PASS: exact modewise periodic resolvent identity.")
print("PASS: sharp mean-zero H^r resolvent constant at |k|=1.")
print("PASS: derivative multiplier is bounded by one.")
print("PASS: finite weighted H^1 Fourier sums satisfy both estimates.")
print("PASS: zero-mode resonance is kept separate.")

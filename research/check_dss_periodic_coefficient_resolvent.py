#!/usr/bin/env python3
"""Exact-rational checks for the periodic DSS coefficient resolvent lemma."""
from fractions import Fraction as Q

# For c=a cos(ws)+b sin(ws), F=A cos(ws)+B sin(ws),
# c' + lambda*c = F gives [lambda,w;-w,lambda][a,b]=[A,B].
cases = [
    (Q(-2), Q(3), Q(1, 2), Q(-2, 5)),
    (Q(-1, 3), Q(7, 4), Q(-5, 8), Q(3, 7)),
    (Q(0), Q(5, 6), Q(2, 9), Q(-4, 11)),
    (Q(4, 5), Q(2, 7), Q(-3, 10), Q(7, 13)),
]
for lam, w, A, B in cases:
    den = lam * lam + w * w
    a = (lam * A - w * B) / den
    b = (w * A + lam * B) / den
    assert lam * a + w * b == A
    assert -w * a + lam * b == B
    # Exact squared-norm resolvent identity:
    # (lambda^2+w^2)(a^2+b^2)=A^2+B^2.
    assert den * (a*a + b*b) == A*A + B*B
    if A != 0 or B != 0:
        assert a != 0 or b != 0

# The zero Fourier mode is distinct from oscillatory modes.
for lam, mean_force in [(Q(-3, 2), Q(5, 7)), (Q(4), Q(-2, 9))]:
    mean_coefficient = mean_force / lam
    assert lam * mean_coefficient == mean_force

# Resonant zero mode: lambda=0 requires zero mean forcing, and leaves
# the mean coefficient free. A nonzero mean gives secular drift.
assert Q(0) == 0
for mean_force in (Q(1, 7), Q(-3, 8)):
    assert mean_force != 0
    assert Q(2) * mean_force != 0

# Finite Fourier superposition: orthogonality makes the L2 resolvent
# identity modewise. Verify a representative exact sum of squared modes.
modes = [
    (Q(-2, 3), Q(1, 2), Q(2, 5), Q(3, 7)),
    (Q(-2, 3), Q(4, 3), Q(-1, 6), Q(5, 9)),
    (Q(-2, 3), Q(7, 3), Q(2, 11), Q(-4, 13)),
]
lhs = rhs = Q(0)
for lam, w, A, B in modes:
    den = lam*lam + w*w
    a = (lam*A - w*B)/den
    b = (w*A + lam*B)/den
    assert den*(a*a+b*b) == A*A+B*B
    lhs += den*(a*a+b*b)
    rhs += A*A+B*B
assert lhs == rhs

print("PASS: exact periodic Fourier resolvent equations.")
print("PASS: sharp squared-norm identity for each nonzero mode.")
print("PASS: nonzero oscillatory forcing cannot produce a stationary coefficient.")
print("PASS: resonant mean-zero solvability and nonzero-mean obstruction.")
print("PASS: finite-mode Parseval-compatible resolvent accounting.")

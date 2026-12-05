#!/usr/bin/env python3
"""Exact-rational checks for relative-periodic DSS Floquet resolvents."""
from fractions import Fraction as Q


def phase_distance(alpha: Q) -> Q:
    """Distance of a rational phase to the nearest integer."""
    residue = alpha % 1
    return min(residue, 1 - residue)


def solve_mode(lam: Q, omega: Q, alpha: Q, k: int, fr: Q, fi: Q):
    """Return exact response and denominator for one shifted Fourier mode."""
    shifted_frequency = omega * (Q(k) + alpha)
    denominator = lam * lam + shifted_frequency * shifted_frequency
    if denominator == 0:
        return None
    cr = (lam * fr + shifted_frequency * fi) / denominator
    ci = (lam * fi - shifted_frequency * fr) / denominator
    assert denominator * (cr * cr + ci * ci) == fr * fr + fi * fi
    return cr, ci, denominator

def solve_pressure_mode(order: int, omega: Q, alpha: Q, n: int, fr: Q, fi: Q):
    """Solve the resonant pressure block D(D-(3+4q)) on one Floquet mode."""
    shifted_frequency = omega * (Q(n) + alpha)
    drift = Q(3 + 4 * order)
    real_multiplier = -(shifted_frequency ** 2)
    imag_multiplier = -(drift * shifted_frequency)
    denominator = shifted_frequency ** 2 * (drift ** 2 + shifted_frequency ** 2)
    if denominator == 0:
        return None
    cr = (fr * real_multiplier + fi * imag_multiplier) / denominator
    ci = (fi * real_multiplier - fr * imag_multiplier) / denominator
    assert denominator * (cr * cr + ci * ci) == fr * fr + fi * fi
    return cr, ci, denominator


# Exact mode identities, including positive, negative, and zero drift.
cases = [
    (Q(1, 2), Q(3, 2), Q(0), 1, Q(2, 5), Q(-1, 7)),
    (Q(-2, 3), Q(5, 4), Q(1, 3), -2, Q(-3, 8), Q(2, 9)),
    (Q(0), Q(7, 5), Q(2, 7), 3, Q(1, 6), Q(5, 11)),
    (Q(3, 4), Q(2, 3), Q(-1, 4), 0, Q(-2, 13), Q(4, 15)),
]
for lam, omega, alpha, k, fr, fi in cases:
    response = solve_mode(lam, omega, alpha, k, fr, fi)
    assert response is not None
    cr, ci, denominator = response
    shifted = omega * (Q(k) + alpha)
    assert denominator == lam * lam + shifted * shifted
    # The derivative multiplier uses the shifted Floquet frequency.
    derivative_sq = shifted ** 2 * (cr * cr + ci * ci)
    forcing_sq = fr * fr + fi * fi
    assert derivative_sq * denominator == shifted ** 2 * forcing_sq
    assert derivative_sq <= forcing_sq


# The ordinary periodic, mean-zero case recovers the scalar sharp constant.
lam, omega = Q(1, 2), Q(1)
scalar_denominator = lam * lam + omega * omega
assert scalar_denominator == Q(5, 4)
scalar_constant_sq = 1 / scalar_denominator
assert scalar_constant_sq == Q(4, 5)


# A nontrivial Floquet phase can reduce the shifted frequency and amplify
# the response relative to the ordinary periodic mean-zero estimate.
rotated_alpha = Q(1, 4)
rotated_k = 0
rotated_denominator = lam * lam + omega * omega * (rotated_k + rotated_alpha) ** 2
rotated_constant_sq = 1 / rotated_denominator
assert rotated_denominator == Q(5, 16)
assert rotated_constant_sq == Q(16, 5)
assert rotated_constant_sq > scalar_constant_sq


# Finite-band sharp bound on the complement of invariant zero-frequency modes.
# For principal phases alpha in [-1/2,1/2), the nearest k is zero, except
# alpha=0 where k=0 is removed and the nearest retained |k| is one.
def complement_min_shift(alpha: Q) -> Q:
    return Q(1) if alpha % 1 == 0 else phase_distance(alpha)


phases = [Q(0), Q(1, 4), Q(-1, 3)]
exact_minimum = min(
    lam * lam + omega * omega * complement_min_shift(alpha) ** 2
    for alpha in phases
)
assert exact_minimum == Q(5, 16)
for alpha in phases:
    for k in range(-8, 9):
        if alpha % 1 == 0 and k == 0:
            continue
        denominator = lam * lam + omega * omega * (Q(k) + alpha) ** 2
        assert denominator >= exact_minimum
assert 1 / exact_minimum == Q(16, 5)




# At the pressure-resonant spherical degree ell=2q+1, the angular constant
# cancels and the operator is D_eta*(D_eta-(3+4q)).
pressure_order = 1
pressure_drift = Q(3 + 4 * pressure_order)
pressure_omega = Q(1)
pressure_alpha = Q(1, 4)
pressure_mode = solve_pressure_mode(
    pressure_order, pressure_omega, pressure_alpha, 0, Q(2, 5), Q(-1, 7)
)
assert pressure_mode is not None
_, _, pressure_denominator = pressure_mode
assert pressure_denominator == Q(785, 256)

# The exact finite-band gap controls the nonresonant pressure inverse.
pressure_phases = [Q(0), Q(1, 4), Q(-1, 3)]
pressure_delta = min(
    Q(1) if alpha % 1 == 0 else phase_distance(alpha)
    for alpha in pressure_phases
)
assert pressure_delta == Q(1, 4)
pressure_minimum = pressure_delta ** 2 * (
    pressure_drift ** 2 + pressure_delta ** 2
)
assert pressure_minimum == Q(785, 256)
for alpha in pressure_phases:
    for n in range(-8, 9):
        if alpha % 1 == 0 and n == 0:
            continue
        xi = pressure_omega * (Q(n) + alpha)
        denominator = xi ** 2 * (pressure_drift ** 2 + xi ** 2)
        assert denominator >= pressure_minimum

# The invariant zero-Floquet pressure mode is an exact compatibility gate.
assert solve_pressure_mode(
    pressure_order, pressure_omega, Q(0), 0, Q(1), Q(0)
) is None

# Rational rotation theta/(2*pi)=1/3 has an invariant weight m=3.
theta_phase = Q(1, 3)
weight = 3
alpha_resonant = (weight * theta_phase) % 1
assert alpha_resonant == 0
resonant = solve_mode(Q(0), Q(1), alpha_resonant, 0, Q(1), Q(0))
assert resonant is None  # nonzero forcing is incompatible
compatible = solve_mode(Q(0), Q(1), alpha_resonant, 0, Q(0), Q(0))
assert compatible is None  # the coefficient is free, not determined


# Finite rational approximation to an irrational angle: the best phase gap
# decreases with the angular cutoff, illustrating the small-divisor search.
alpha_approx = Q(4142135623730951, 10**16)
previous = Q(1)
for cutoff in (8, 16, 32, 64, 128, 256):
    gap = min(phase_distance(m * alpha_approx) for m in range(1, cutoff + 1))
    assert 0 < gap <= Q(1, cutoff)
    assert gap <= previous
    previous = gap


print("PASS: exact shifted Floquet mode identities.")
print("PASS: ordinary periodic mean-zero constant is recovered.")
print("PASS: nontrivial monodromy phase can amplify a coefficient response.")
print("PASS: finite-band sharp resolvent bound excludes only invariant zero modes.")
print("PASS: rational rotations create exact resonant angular weights.")
print("PASS: resonant pressure block has exact Floquet multiplier and finite-band gap.")
print("PASS: finite angular cutoffs exhibit the Dirichlet small-divisor trend.")

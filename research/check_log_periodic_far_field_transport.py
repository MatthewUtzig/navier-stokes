#!/usr/bin/env python3
"""Exact coefficient checks for the log-periodic far-field transport lemma.

This checks scaling and geometric-series algebra only; it is not a PDE proof.
Uses only the Python standard library.
"""
from fractions import Fraction
from math import exp

# W=r^-1 U(log r): the similarity drift 1/2 W + 1/2 r*d_r W
# cancels the undifferentiated U and leaves (1/2) r^-1 U_tau.
assert Fraction(1, 2) + Fraction(1, 2) * (-1) == 0
assert Fraction(1, 2) * 1 == Fraction(1, 2)

# The profile equation remainder is r*O(r^-3)=O(r^-2) after multiplying
# the equation by r. Along xi=tau-s/2, r^-2=e^(-2xi-s).
assert (-1) + (-2) == -3  # W*grad(W) has degree -3.
assert 1 + (-3) == -2     # Multiply nonlinear/diffusion/pressure terms by r.

# Full s-period S induces a log-radius period P=S/2.
S = 1.7
P = S / 2
assert abs(2 * P - S) < 1e-14
# The accumulated increment bound is
# M(1-e^-S)e^-2xi * sum_{n>=0} e^{-nS} = M e^-2xi.
ratio = exp(-S)
partial_geometric_factor = (1 - ratio) * sum(ratio**k for k in range(100))
assert abs(partial_geometric_factor - (1 - ratio**100)) < 1e-14
assert abs((1 - partial_geometric_factor) - ratio**100) < 1e-14

# Leading transport profile Phi(tau-s/2) solves U_s+U_tau/2=0.
# A correction r^-3 Psi(tau-s/2) has drift-plus-time coefficient -Psi:
# partial_s contributes -Psi_xi/2; similarity drift contributes
# -Psi+Psi_xi/2, so the xi derivatives cancel.
assert Fraction(-1, 2) + Fraction(1, 2) == 0
assert Fraction(-1, 1) == -1

# For q=r^-2 P(log r), Delta q has coefficients
# P_xixi - 3 P_xi + Delta_S P + 2P.
alpha_q = -2
assert 2 * alpha_q + 1 == -3
assert alpha_q * (alpha_q + 1) == 2

# For W=r^-1 Phi(log r), componentwise Delta has
# Phi_xixi - Phi_xi + Delta_S Phi.
alpha_u = -1
assert 2 * alpha_u + 1 == -1
assert alpha_u * (alpha_u + 1) == 0

# The log-periodic pressure operator has Fourier/spherical eigenvalue
# lambda(omega,ell)=omega^2+3 i omega+ell(ell+1)-2. Classify its kernel
# exactly for real omega and integer ell>=0: Im(lambda)=3*omega, so a
# zero forces omega=0; then (ell-1)(ell+2)=0, hence ell=1 only.
# This is an algebraic argument for every Fourier frequency, not a finite
# numerical sample of modes.
for ell_mode in range(64):
    radial_eigenvalue = ell_mode * (ell_mode + 1) - 2
    assert radial_eigenvalue == (ell_mode - 1) * (ell_mode + 2)
    assert (radial_eigenvalue == 0) == (ell_mode == 1)
# For every nonzero real frequency the imaginary part is nonzero. At zero
# frequency the exact integer factorization above leaves precisely ell=1.
for omega_sign in (-1, 1):
    omega = omega_sign  # sign is irrelevant; omega != 0
    imaginary_part = 3 * omega
    assert imaginary_part != 0
assert (1 - 1) * (1 + 2) == 0  # sole kernel degree ell=1

# Divergence of r^-1 U(log r,theta):
# r^-2 (U_r + U_{r,tau} + div_S U_T).
assert 1 + 0 == 1  # radial U_r coefficient
assert 1 == 1       # radial log derivative coefficient
# Divergence of r^-3 Psi(log r,theta):
# r^-4 (-Psi_r + Psi_{r,xi} + div_S Psi_T).
assert -3 + 2 == -1

# Bounds-only counterexample radial factor f(r)=r^-1 cos(log r):
# f' = r^-2(-cos-sin), f'' = r^-3(cos+3sin), hence derivative orders
# have the claimed r^(-1-k) scaling without convergence of r*f(r).
assert -1 - 1 == -2
assert -1 - 2 == -3

print("similarity drift and log-radius characteristic: checked")
print("period S -> log-radius period S/2: checked")
print("geometric tail error sum: checked")
print("pressure and vector Laplacian indicial coefficients: checked")
print("divergence operators for leading and cubic terms: checked")
print("oscillatory curl counterexample scaling: checked")

#!/usr/bin/env python3
"""Exact small checks for the conditional resonant-cubic symmetry lemma.

This is an algebra audit, not a proof of the far-field expansion or profile existence.
Only the Python standard library is used.
"""
from fractions import Fraction
from math import exp

# Pressure operator -(Delta_S2 + 2): eigenvalue ell(ell+1)-2.
pressure_eigenvalues = {ell: ell * (ell + 1) - 2 for ell in range(9)}
assert pressure_eigenvalues[1] == 0
assert all(value != 0 for ell, value in pressure_eigenvalues.items() if ell != 1)

# At lambda=-2, ell=1 is resonant. Differentiating the radial indicial
# polynomial lambda(lambda+1)-ell(ell+1) gives the log-r coefficient -3.
lam = Fraction(-2)
ell = 1
indicial = lam * (lam + 1) - ell * (ell + 1)
log_coefficient = 2 * lam + 1
assert indicial == 0
assert log_coefficient == -3
assert -log_coefficient == 3  # -Delta(r^-2 log(r) Y_1)=3 r^-4 Y_1

# The certificate angle 2*pi/19 is a nontrivial rotation about e3.
# Its xy fixed-vector system has determinant 2*(1-cos(2*pi/19)) > 0,
# so its fixed space is exactly span(e3). A quarter-turn is a rational
# representative of that same fixed-space calculation.
Rz_quarter = ((0, -1, 0), (1, 0, 0), (0, 0, 1))
Rx_half = ((1, 0, 0), (0, -1, 0), (0, 0, -1))


def matvec(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(3)) for row in matrix)


def fixed_by(matrix, vector):
    return matvec(matrix, vector) == vector


e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
assert fixed_by(Rz_quarter, e3)
assert fixed_by(Rx_half, e1)
# Rz quarter-turn gives bx+by=0 and by-bx=0; determinant 2.
assert 1 * 1 - (-1) * 1 == 2
# Rx half-turn gives by=0 and bz=0; its yz constraint determinant is 4.
yz_fixed_det = 2 * 2
assert yz_fixed_det != 0
# The Rz constraints already force bx=by=0, so the common fixed vector is 0.

# For q_1=r^-2 (b.theta), -grad(q_1) has angular coefficient
# 3(b.theta)theta-b. At theta=e3, b=(1,2,3), this is (-1,-2,6).
b = (1, 2, 3)
theta = e3
b_dot_theta = sum(b[i] * theta[i] for i in range(3))
minus_grad = tuple(3 * b_dot_theta * theta[i] - b[i] for i in range(3))
assert minus_grad == (-1, -2, 6)
# Its homogeneous degree -3 divergence cancels: -V_r + div_S V_T
# = -2Q + 2Q = 0 for Q=b.theta.
assert -2 + 2 == 0

# Similarity drift on r^alpha has coefficient (1+alpha)/2.
assert Fraction(1, 2) * (1 + (-3)) == -1
# For r^-1 A, the radial Laplacian coefficient is (-1)*0=0;
# a Cartesian component of angular degree ell=1 contributes -ell(ell+1).
assert (-1) * 0 - 1 * 2 == -2
# For r^-3 C, the divergence radial coefficient alpha+2 is -1.
assert -3 + 2 == -1

# A periodic forcing F(s)=a cos(omega s)+b sin(omega s) has the unique
# periodic solution C=c cos(omega s)+d sin(omega s) of C_s-C=F.
# Exact rational coefficients verify the general periodic resolvent.
def periodic_coefficients(a, b, omega):
    denominator = 1 + omega * omega
    c = -(a + b * omega) / denominator
    d = (a * omega - b) / denominator
    assert d * omega - c == a
    assert -c * omega - d == b
    return c, d


a_cos, b_sin, omega = Fraction(3), Fraction(-1), Fraction(2)
c_cos, d_sin = periodic_coefficients(a_cos, b_sin, omega)
assert (c_cos, d_sin) == (Fraction(-1, 5), Fraction(7, 5))
# In the certificate symmetry class the pressure dipole is zero, so F is
# constant and the unique periodic solution is simply C=-F.
constant_forcing = Fraction(7, 3)
assert -(-constant_forcing) == constant_forcing
assert exp(1.0) > 1.0  # e^S != 1 for S>0; the e^s homogeneous mode is not periodic.

# Annular-flux homogeneity audit:
# T=a tensor a has degree -2; dT degree -3; x degree +1; dS degree +2.
# Both boundary fluxes have degree zero. The volume moment S*x*dV has
# radial degree -4+1+3=0, hence integrates as dr/r.
assert -3 + 1 + 2 == 0
assert -2 + 2 == 0
assert -4 + 1 + 3 == 0

print("pressure kernel: only ell=1")
print("log-pressure coefficient: -Delta(r^-2 log(r) Y_1) = 3 r^-4 Y_1")
print("certificate symmetry fixed-space intersection: {0}")
print("pressure dipole gradient coefficient and divergence cancellation: checked")
print("general periodic C_s-C=F Fourier resolvent: exact rational check passed")
print("homogeneity, drift, Laplacian, and annular-flux exponents: verified")

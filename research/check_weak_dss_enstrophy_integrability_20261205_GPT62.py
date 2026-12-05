#!/usr/bin/env python3
"""Exact-rational exponent/sign checks for the weak DSS enstrophy argument.

This checks bookkeeping only; it does not verify PDE identities, the local
Hilbert-triple chain rule, or a Navier--Stokes theorem.
"""
from fractions import Fraction as F


def interpolation(theta: F, time_a: F, time_b: F,
                  space_a: F, space_b: F) -> tuple[F, F]:
    return ((1 - theta) * time_a + theta * time_b,
            (1 - theta) * space_a + theta * space_b)


# L^infty_s L^2_y intersect L^2_s L^6_y -> L^4_s L^3_y.
assert interpolation(F(1, 2), F(0), F(1, 2), F(1, 2), F(1, 6)) == (
    F(1, 4), F(1, 3)
)

# The same intersection -> L^8_s L^(12/5)_y.
assert interpolation(F(1, 4), F(0), F(1, 2), F(1, 2), F(1, 6)) == (
    F(1, 8), F(5, 12)
)

# W * Omega * grad(Omega): space L^1, time L^(4/3), hence L^1 on finite P.
assert F(1, 6) + F(1, 3) + F(1, 2) == 1
assert F(0) + F(1, 4) + F(1, 2) == F(3, 4) < 1

# grad(W) * Omega * Omega: space L^1, time L^(4/3), hence L^1 on finite P.
assert 3 * F(1, 3) == 1
assert 3 * F(1, 4) == F(3, 4) < 1

# W * Omega^2: L^infty_s L^6_y times (L^8_s L^(12/5)_y)^2.
assert F(1, 6) + 2 * F(5, 12) == 1
assert F(0) + 2 * F(1, 8) == F(1, 4)  # L^4_s L^1_y.

# W * Omega is L^4_s L^2_y, so its divergence is locally L^4_s H^-1.
assert F(1, 6) + F(1, 3) == F(1, 2)
assert F(0) + F(1, 4) == F(1, 4)

# grad(W) * Omega is L^2_s L^(3/2)_y, which embeds locally in H^-1.
assert F(1, 3) + F(1, 3) == F(2, 3)
assert F(1, 4) + F(1, 4) == F(1, 2)

# Diffusion cutoff error: grad(Omega) and Omega are both L^2 in space-time.
assert F(1, 2) + F(1, 2) == 1  # time
assert F(1, 2) + F(1, 2) == 1  # space

# Curling (1/2)W + (1/2)(y.grad W) yields Omega + (1/2)y.grad Omega.
curl_amplitude_omega = F(1, 2)
curl_drift_commutator_omega = F(1, 2)
total_explicit_omega = curl_amplitude_omega + curl_drift_commutator_omega
assert total_explicit_omega == 1

# Pairing (1/2)y.grad Omega with Omega contributes -3/4 ||Omega||_2^2
# in dimension 3; the explicit +Omega contributes +1 ||Omega||_2^2.
dilation_pairing = -F(3, 4)
explicit_pairing = total_explicit_omega
net_similarity_coefficient = dilation_pairing + explicit_pairing
assert net_similarity_coefficient == F(1, 4)

# chi_R(y)=chi(y/R): grad chi_R = O(R^-1), y.grad chi_R = O(R^0).
cutoff_gradient_power = -1
coordinate_power = 1
assert cutoff_gradient_power < 0
assert coordinate_power + cutoff_gradient_power == 0

# Quantitative flux bound: L8 -> L2 on [0,P] contributes P^(3/4);
# the common weak-profile constant contributes C0^(1/6+3/4+1/4)=C0^(7/6).
assert F(1, 2) - F(1, 8) == F(3, 8)
assert 2 * F(3, 8) == F(3, 4)
assert F(1, 6) + F(3, 2) * F(1, 2) + F(1, 2) * F(1, 2) == F(7, 6)

# Residual RMS normalization: F_rms H_rms carries P^(-1);
# an H^-1 vorticity residual paired with ||Omega||_(L2 H1) carries P^(-1/2).
assert -F(1, 2) - F(1, 2) == -1
assert -1 + F(1, 2) == -F(1, 2)

# Mean-stretching upper bound: time Holder contributes P^(1/4)/P=P^(-3/4);
# common C0 bound contributes (G0^2)^(3/4) (H0^2)^(3/4)=C0^(3/2).
assert F(1, 4) - 1 == -F(3, 4)
assert F(3, 4) + F(3, 4) == F(3, 2)

print("PASS: L4L3 interpolation")
print("PASS: L8L(12/5) interpolation")
print("PASS: transport and stretching products are integrable")
print("PASS: transport cutoff flux and local H^-1 exponents")
print("PASS: curl/drift enstrophy coefficient is +1/4")
print("PASS: diffusion and dilation cutoff exponents")
print("LIMIT: algebra/exponents only; no PDE proof or certificate verified")

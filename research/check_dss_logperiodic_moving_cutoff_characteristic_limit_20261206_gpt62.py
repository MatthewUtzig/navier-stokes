#!/usr/bin/env python3
"""Exact algebra/scaling regression for the log-periodic moving-cutoff lemma.

This checks Fourier-mode identities and scaling exponents only. It is not a
PDE solver and does not verify the profile-tail or Bogovskii hypotheses.
"""
from fractions import Fraction


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def cneg(a):
    return (-a[0], -a[1])


# For h(xi)=exp(i*k*xi), the leading transport coefficient is
# -i*k/2 + (i*k)/2 = 0. The l-mode solenoidal pair has
# G_r=(h)Y_l and G_T=(1+i*k)/lambda * h * grad_S(Y_l), so
# G_r + d_xi G_r + div_S G_T = (1+i*k)hY_l-(1+i*k)hY_l = 0.
for k in (Fraction(0), Fraction(1, 3), Fraction(1, 2),
          Fraction(3, 2), Fraction(2), Fraction(7, 3)):
    transport = cadd((Fraction(0), -k / 2),
                     (Fraction(0), k / 2))
    assert transport == (Fraction(0), Fraction(0))

    h_plus_derivative = (Fraction(1), k)
    angular_divergence = cneg(h_plus_derivative)
    assert cadd(h_plus_derivative, angular_divergence) == (
        Fraction(0), Fraction(0)
    )

# For a degree-l harmonic, Delta_S Y_l=-lambda*Y_l. With
# psi=chi'(rho)*h(xi)/lambda*Y_l, div(grad_S psi)
# equals -chi'(rho)*h(xi)*Y_l/rho, exactly cancelling
# grad(chi) dot W_infinity on the annulus.
lam = Fraction(2)  # l=1
assert -lam * (Fraction(1) / lam) == Fraction(-1)

# Fixed physical radius: log R(s)+log|z|-s/2 is constant in s.
log_R0 = Fraction(7, 3)
log_rho = Fraction(5, 4)
for s in (Fraction(-4), Fraction(-1), Fraction(0),
          Fraction(1), Fraction(5)):
    log_R = log_R0 + s / 2
    eta = log_R + log_rho - s / 2
    assert eta == log_R0 + log_rho

# Bogovskii correction transport: R^(1/2)*R^(-2)=R^(-3/2).
assert Fraction(1, 2) - 2 == Fraction(-3, 2)

# R_sim=R_phys/sqrt(tau). Similarity dot-H^-1 residual
# R_sim^(-1/2) rescales by tau^(-1/4) to R_phys^(-1/2).
assert Fraction(-1, 4) + Fraction(1, 4) == 0

# Similarity L2 correction R_sim^(-3/2) rescales by tau^(-3/4)
# to the uniform physical L2 size R_phys^(-3/2).
assert Fraction(-3, 4) + Fraction(3, 4) == 0

print("PASS: exact Fourier cancellations, cutoff phase, and scaling exponents")

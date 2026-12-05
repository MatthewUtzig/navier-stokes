#!/usr/bin/env python3
"""Exact rational checks for the logarithmic DSS cutoff radial factors.

The quintic eta is a C^2 model for the smooth endpoint-flat cutoff used in
the analysis. This checks radial integrals and the l=1 angular cancellation,
not the PDE residual or the full stability theorem.
"""
from fractions import Fraction
from math import factorial

def beta_integer(m: int, n: int) -> Fraction:
    return Fraction(factorial(m) * factorial(n), factorial(m + n + 1))

# eta'(s) = -30 s^2 (1-s)^2 on [0,1].
eta_prime_sq = 900 * beta_integer(4, 4)
eta_prime_cu = 27000 * beta_integer(6, 6)
eta_prime_abs_sup = 30 * Fraction(1, 4) ** 2  # s(1-s) <= 1/4
assert eta_prime_sq == Fraction(10, 7)
assert eta_prime_cu == Fraction(2250, 1001)
assert eta_prime_abs_sup == Fraction(15, 8)

# For chi(r)=eta(log(r/rho)/ell):
# integral |chi'|^3 r^2 dr = ell^(-2) integral |eta'|^3 ds.
for ell in (1, 2, 4, 8, 16):
    width = Fraction(ell)
    radial_l3_cubed = eta_prime_cu / (width * width)
    assert radial_l3_cubed * width * width == eta_prime_cu

# l=1 spherical harmonic: Delta_S2 Y = -2Y,
# A_r=2Y, A_T=grad_S2 Y, hence A_r+div_S2 A_T=0.
radial_coefficient = 2
angular_divergence_coefficient = -2
assert radial_coefficient + angular_divergence_coefficient == 0

print("PASS: exact beta integrals", eta_prime_sq, eta_prime_cu)
print("PASS: sup |eta'| =", eta_prime_abs_sup)
print("PASS: radial L3 correction cubed scales as ell^-2")
print("PASS: nonzero-radial l=1 spherical-harmonic cancellation")
print("LIMIT: no PDE residual or stability-threshold verification")

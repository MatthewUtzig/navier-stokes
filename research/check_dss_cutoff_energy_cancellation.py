#!/usr/bin/env python3
"""Exact-rational check of the radial cutoff drift cancellation."""
from fractions import Fraction as Q


def multiply(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def derivative(p):
    return [Q(i) * p[i] for i in range(1, len(p))]


def integral_zero_one(p):
    return sum((coefficient / Q(i + 1)
                for i, coefficient in enumerate(p)), Q(0))


# On the transition interval, t = rho - 1 and chi(t)=1-3t^2+2t^3.
chi = [Q(1), Q(0), Q(-3), Q(2)]
chi_squared = multiply(chi, chi)
chi_prime = derivative(chi)
rho_times_chi_prime = multiply([Q(1), Q(1)], chi_prime)
drift_integrand = multiply(chi, rho_times_chi_prime)

# The inner interval 0 <= rho <= 1 contributes exactly one to integral chi^2.
energy_integral = Q(1) + integral_zero_one(chi_squared)
drift_integral = integral_zero_one(drift_integrand)

assert energy_integral == Q(48, 35)
assert drift_integral == Q(-24, 35)
assert Q(1, 4) * energy_integral + Q(1, 2) * drift_integral == 0

print("integral chi^2 =", energy_integral)
print("integral chi*rho*chi' =", drift_integral)
print("renormalized leading coefficient =",
      Q(1, 4) * energy_integral + Q(1, 2) * drift_integral)
print("PASS: exact rational cutoff cancellation")

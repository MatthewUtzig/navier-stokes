#!/usr/bin/env python3
"""Exact rational check of the matched leading cutoff-energy coefficients.

This verifies the one-dimensional quintic-cutoff integration identities only.
It does not verify a Navier--Stokes profile or any far-field hypothesis.
"""
from fractions import Fraction

ZERO = Fraction(0)
ONE = Fraction(1)


def multiply(left, right):
    result = [ZERO] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def derivative(poly):
    return [Fraction(i) * poly[i] for i in range(1, len(poly))]


def integral_0_1(poly):
    return sum(
        (coefficient / Fraction(i + 1)
         for i, coefficient in enumerate(poly)),
        ZERO,
    )


def multiply_by_one_plus_z(poly):
    result = [ZERO] * (len(poly) + 1)
    for i, coefficient in enumerate(poly):
        result[i] += coefficient
        result[i + 1] += coefficient
    return result


# On rho in [0, 1], chi=1. On rho=1+z, z in [0, 1],
# chi=1-10 z^3+15 z^4-6 z^5 (a C^2 quintic transition).
chi = [ONE, ZERO, ZERO, Fraction(-10), Fraction(15), Fraction(-6)]
chi_squared = multiply(chi, chi)
chi_prime = derivative(chi)
chi_chi_prime = multiply(chi, chi_prime)
chi_squared_prime = derivative(chi_squared)
rho_chi_squared_prime = multiply_by_one_plus_z(chi_squared_prime)

# E_R / (R * angular_mass) = integral_0^2 chi(rho)^2 d rho.
energy_coefficient = ONE + integral_0_1(chi_squared)

# D_R / (R * angular_mass) = 2 integral_1^2 rho*chi*chi' d rho.
# The transition coordinate is rho=1+z, so compute this independently.
dilation_coefficient = 2 * integral_0_1(
    multiply_by_one_plus_z(chi_chi_prime)
)

# h(rho) = chi^2 + rho*(chi^2)' = (rho*chi^2)'.
# Integrate h independently over [0,1] and [1,2].
h_transition = [
    (chi_squared[i] if i < len(chi_squared) else ZERO)
    + (rho_chi_squared_prime[i]
       if i < len(rho_chi_squared_prime) else ZERO)
    for i in range(max(len(chi_squared), len(rho_chi_squared_prime)))
]
h_integral = ONE + integral_0_1(h_transition)

assert energy_coefficient == Fraction(643, 462)
assert dilation_coefficient == Fraction(-643, 462)
assert energy_coefficient + dilation_coefficient == ZERO
assert h_integral == ZERO

# The same coefficient cancellation holds for every positive cutoff scale R.
for radius in (Fraction(1), Fraction(2), Fraction(7), Fraction(19, 3)):
    energy = radius * energy_coefficient
    dilation = radius * dilation_coefficient
    assert energy + dilation == ZERO

print(f"energy coefficient:   {energy_coefficient}")
print(f"dilation coefficient: {dilation_coefficient}")
print(f"integral of h:         {h_integral}")
print(f"combined coefficient: {energy_coefficient + dilation_coefficient}")
print("exact rational cutoff cancellation verified")

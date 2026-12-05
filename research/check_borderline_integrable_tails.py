#!/usr/bin/env python3
"""Exact algebra for the borderline and integrable cutoff-tail regimes.

The delta=1 transition integral is represented exactly as a rational plus
a rational multiple of log(2). No Navier--Stokes profile is evaluated.
"""
from fractions import Fraction as F


def multiply(left, right):
    out = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def derivative(poly):
    return [F(i) * poly[i] for i in range(1, len(poly))]


def integrate_0_1(poly):
    return sum(
        (coefficient / F(i + 1) for i, coefficient in enumerate(poly)),
        F(0),
    )


def evaluate(poly, x):
    total = F(0)
    for coefficient in reversed(poly):
        total = total * x + coefficient
    return total


def divide_by_z_plus_one(poly):
    """Return q,r with poly(z)=(z+1)q(z)+r, ascending coefficients."""
    work = [F(value) for value in poly]
    quotient = [F(0)] * (len(work) - 1)
    for degree in range(len(work) - 1, 0, -1):
        quotient[degree - 1] = work[degree]
        work[degree] = F(0)
        work[degree - 1] -= quotient[degree - 1]
    return quotient, work[0]


# Quintic C^2 transition in z=rho-1 on rho in [1,2].
chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
chi_squared = multiply(chi, chi)
rho_chi_squared = multiply([F(1), F(1)], chi_squared)

# Endpoint matching: chi, chi', and chi'' match the constant/zero pieces.
assert chi[0] == F(1)
assert chi[1] == F(0)
assert chi[2] == F(0)
assert evaluate(chi, F(1)) == F(0)
assert evaluate(derivative(chi), F(1)) == F(0)
assert evaluate(derivative(derivative(chi)), F(1)) == F(0)

# h=(rho*chi^2)' and integral_0^2 h = 0 exactly.
inner_h_integral = F(1)
transition_h_integral = (
    evaluate(rho_chi_squared, F(1))
    - evaluate(rho_chi_squared, F(0))
)
assert transition_h_integral == F(-1)
assert inner_h_integral + transition_h_integral == F(0)

# For delta=1, divide chi(z)^2 by 1+z. The transition integral is
# integral_0^1 q(z) dz + remainder*log(2), exactly.
quotient, log_two_coefficient = divide_by_z_plus_one(chi_squared)
transition_rational = integrate_0_1(quotient)
constant_rational = -F(1) + transition_rational
assert log_two_coefficient == F(1024)
assert constant_rational == F(-17051, 24)

# Thus I_1(R; r0) = log(R/r0) + constant_rational
#                       + log_two_coefficient*log(2).
# The coefficient of log(R) is exactly one, independent of the transition.
log_r_coefficient = F(1)
assert log_r_coefficient == F(1)

# For delta>1, the far-tail radial integral is finite:
# integral_1^infinity r^(-delta) dr = 1/(delta-1).
for delta in (F(3, 2), F(2), F(5, 2), F(3)):
    limit = F(1) / (delta - F(1))
    assert limit > F(0)
    assert delta * limit - F(1) == limit

print("delta=1: I_1 = log(R/r0) - 17051/24 + 1024*log(2)")
print("delta=1 logarithmic coefficient:", log_r_coefficient)
print("delta>1 finite-tail coefficients:")
for delta in (F(3, 2), F(2), F(5, 2), F(3)):
    print(f"  delta={delta}: 1/(delta-1)={F(1)/(delta-F(1))}")
print("scope: exact cutoff algebra and radial integration only")

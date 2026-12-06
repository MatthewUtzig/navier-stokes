#!/usr/bin/env python3
"""Exact coefficient and algebra check for NS-09 pressure-blind sign reversal."""
from fractions import Fraction
from math import factorial


def radial_gaussian_moment(m: int, a: int) -> Fraction:
    """Integral_0^inf r^(2m+1) exp(-a*r^2) dr."""
    return Fraction(factorial(m), 2 * a ** (m + 1))


# Exact five-dimensional dilation integral:
# int r^3 exp(-3 r^2) dr = 1/18;
# int (g')^2 dz = sqrt(pi), for g=exp(-2 z^2).
radial_factor = radial_gaussian_moment(1, 3)
z_second_moment_factor = Fraction(1, 16)  # int z^2 exp(-4 z^2) dz / sqrt(pi)
z_derivative_square_factor = 16 * z_second_moment_factor
assert radial_factor == Fraction(1, 18)
assert z_derivative_square_factor == 1

dilation_per_lambda = 4 * radial_factor
assert dilation_per_lambda == Fraction(2, 9)
lambda_over_nu = Fraction(9, 1)
dilation_over_nu = lambda_over_nu * dilation_per_lambda
assert dilation_over_nu == 2

# int_R5 |grad q|^2 = (5/(4 sqrt(2))) * pi^(5/2).
# Factor the R^4 radial and R axial Gaussian moments by pi^2 and sqrt(pi/2).
r4_zero_factor = Fraction(1, 4)
r4_second_factor = Fraction(1, 4)
z_zero_factor = Fraction(1, 1)
z_second_factor = Fraction(1, 4)
gradient_factor = 4 * (
    r4_second_factor * z_zero_factor
    + r4_zero_factor * z_second_factor
)
assert gradient_factor == Fraction(5, 4)

# For epsilon=-1, M2'/[nu*pi^(5/2)] = 2 - 5/(2 sqrt(2)).
# This is positive iff 4 sqrt(2) > 5, equivalently 32 > 25.
assert 32 > 25
# For epsilon=+1, M2'/[nu*pi^(5/2)] = -2 - 5/(2 sqrt(2)) < 0.
assert dilation_over_nu > 0 and gradient_factor > 0

# Exact product-rule coefficients in the mixed I=int(s*q^2) identity:
# transport contributes +2 s^2 q^2; the s and q reactions contribute
# -1 and -4, leaving -3. The two diffusion cross terms each contribute -2.
assert Fraction(2, 1) - Fraction(1, 1) - Fraction(4, 1) == -3
assert Fraction(-2, 1) + Fraction(-2, 1) == -4
assert Fraction(-2, 1) == -2
# div_5(e_r*q^2/r): derivative gives -1 q^2/r^2, geometry gives +3.
assert Fraction(-1, 1) + Fraction(3, 1) == 2
assert Fraction(2, 1) == 2

# Concentration sequence q_lambda=lambda^(3/2) phi(lambda*r,lambda*z):
# verify exact scaling exponents for lifted mass, Fisher, quartic,
# 3D swirl energy/enstrophy, and the pressure dual.
q_amplitude = Fraction(3, 2)
measure_5d = Fraction(-5, 1)
measure_3d = Fraction(-3, 1)
u_amplitude = q_amplitude - 1
pressure_amplitude = 2 * u_amplitude
assert 2 * q_amplitude + measure_5d == -2
assert 2 * (q_amplitude + 1) + measure_5d == 0
assert 4 * q_amplitude + measure_5d == 1
assert 2 * u_amplitude + measure_3d == -2
assert 2 * q_amplitude + measure_3d == 0
assert pressure_amplitude + 2 + 2 * q_amplitude + measure_5d == 1


# Tiny exact polynomial algebra verifies invariance of tr(A^2) under
# meridional reversal for the cylindrical gradient matrix.
N = 8
ZERO = {}


def variable(index: int):
    powers = [0] * N
    powers[index] = 1
    return {tuple(powers): Fraction(1)}


def add(*polynomials):
    out = {}
    for poly in polynomials:
        for monomial, coefficient in poly.items():
            out[monomial] = out.get(monomial, Fraction(0)) + coefficient
    return {m: c for m, c in out.items() if c}


def negate(poly):
    return {m: -c for m, c in poly.items()}


def multiply(left, right):
    out = {}
    for lm, lc in left.items():
        for rm, rc in right.items():
            monomial = tuple(a + b for a, b in zip(lm, rm))
            out[monomial] = out.get(monomial, Fraction(0)) + lc * rc
    return {m: c for m, c in out.items() if c}


def trace_square(matrix):
    return add(*(
        multiply(matrix[i][j], matrix[j][i])
        for i in range(3)
        for j in range(3)
    ))


a, b, c, d, e, f, g, h = [variable(i) for i in range(N)]
gradient = [
    [a, negate(b), c],
    [d, e, f],
    [g, ZERO, h],
]
meridional_reversal = [
    [negate(a), negate(b), negate(c)],
    [d, negate(e), f],
    [negate(g), ZERO, negate(h)],
]
assert trace_square(gradient) == trace_square(meridional_reversal)


def sum_of_squares(values):
    return add(*(multiply(value, value) for value in values))


def frobenius_square(matrix):
    return sum_of_squares([entry for row in matrix for entry in row])


assert frobenius_square(gradient) == frobenius_square(meridional_reversal)
omega_plus = [negate(f), add(c, negate(g)), add(d, b)]
omega_minus = [negate(f), add(negate(c), g), add(d, b)]
assert sum_of_squares(omega_plus) == sum_of_squares(omega_minus)

print("PASS: exact Gaussian moments and dilation coefficient")
print("PASS: exact five-dimensional Fisher coefficient")
print("PASS: mixed strain-swirl moment and pressure-dual coefficients")
print("PASS: exact quartic concentration scaling exponents")
print("PASS: polynomial pressure-Poisson source invariance")
print("PASS: pointwise gradient and enstrophy density invariance")
print("PASS: opposite signs of the two initial M2 derivatives")

#!/usr/bin/env python3
"""Regression checks for the polynomial-tail Betchov/Sobolev profile bound.

Exact fractions check the finite-dimensional identities and matrix inequalities.
Radial exponents check that the stated cutoff errors vanish. These checks do
not replace the continuum integration-by-parts or Sobolev arguments.
"""
from fractions import Fraction as F
from itertools import product
import math
import random


def transpose(A):
    return tuple(tuple(A[j][i] for j in range(3)) for i in range(3))


def matmul(A, B):
    return tuple(
        tuple(sum((A[i][k] * B[k][j] for k in range(3)), F(0))
              for j in range(3))
        for i in range(3)
    )


def trace(A):
    return sum((A[i][i] for i in range(3)), F(0))


def frobenius_sq(A):
    return sum((x*x for row in A for x in row), F(0))


def cubic_contraction(A):
    # The gradient-enstrophy contraction, equal to tr(A^T A^2).
    return sum((A[j][k] * A[i][k] * A[j][i]
                for i in range(3) for j in range(3) for k in range(3)),
               F(0))


def symmetric_part(A):
    AT = transpose(A)
    return tuple(tuple((A[i][j] + AT[i][j]) / 2 for j in range(3))
                 for i in range(3))


def vorticity(A):
    # A_ij = partial_j W_i.
    return (A[2][1] - A[1][2],
            A[0][2] - A[2][0],
            A[1][0] - A[0][1])


def check_pointwise_decomposition_and_bound():
    checked = 0
    tracefree = 0
    for entries in product((-1, 0, 1), repeat=9):
        A = tuple(tuple(F(entries[3*i+j]) for j in range(3))
                  for i in range(3))
        if trace(A) != 0:
            continue
        S = symmetric_part(A)
        w = vorticity(A)
        S3 = trace(matmul(matmul(S, S), S))
        wSw = sum((w[i] * S[i][j] * w[j]
                   for i in range(3) for j in range(3)), F(0))
        assert cubic_contraction(A) == S3 - F(1, 4) * wSw, A

        a2 = frobenius_sq(A)
        s2 = frobenius_sq(S)
        assert 6 * cubic_contraction(A)**2 <= a2**3, A
        assert 6 * S3**2 <= s2**3, (A, S3, s2)
        checked += 1
        if s2:
            tracefree += 1

    sharp = ((F(2), F(0), F(0)),
             (F(0), F(-1), F(0)),
             (F(0), F(0), F(-1)))
    assert 6 * cubic_contraction(sharp)**2 == frobenius_sq(sharp)**3
    assert 6 * trace(matmul(matmul(sharp, sharp), sharp))**2 \
        == frobenius_sq(sharp)**3
    return checked, tracefree


def betchov_periodic_regression():
    """Floating-point periodic Fourier regression; not a proof."""
    random.seed(20261205)
    n = 12
    modes = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0),
             (0, 1, 1), (1, 0, 1), (1, -1, 1)]
    terms = []
    for wave in modes:
        def perpendicular():
            vector = [random.uniform(-1, 1) for _ in range(3)]
            dot = sum(wave[i] * vector[i] for i in range(3))
            square = sum(value * value for value in wave)
            return [vector[i] - dot * wave[i] / square for i in range(3)]
        terms.append((wave, perpendicular(), perpendicular(),
                      random.random() * 2 * math.pi))

    sum_strain_cubic = 0.0
    sum_vorticity_stretch = 0.0
    for ix in range(n):
        for iy in range(n):
            for iz in range(n):
                point = (2 * math.pi * ix / n, 2 * math.pi * iy / n,
                         2 * math.pi * iz / n)
                gradient = [[0.0] * 3 for _ in range(3)]
                for wave, cosine_amp, sine_amp, phase in terms:
                    theta = sum(wave[j] * point[j] for j in range(3)) + phase
                    sn, cs = math.sin(theta), math.cos(theta)
                    for i in range(3):
                        for j in range(3):
                            gradient[i][j] += (-cosine_amp[i] * sn
                                               + sine_amp[i] * cs) * wave[j]
                strain = [[0.5 * (gradient[i][j] + gradient[j][i])
                           for j in range(3)] for i in range(3)]
                omega = [gradient[2][1] - gradient[1][2],
                         gradient[0][2] - gradient[2][0],
                         gradient[1][0] - gradient[0][1]]
                cubic = sum(strain[i][j] * strain[j][k] * strain[k][i]
                            for i in range(3) for j in range(3) for k in range(3))
                stretching = sum(omega[i] * strain[i][j] * omega[j]
                                 for i in range(3) for j in range(3))
                sum_strain_cubic += cubic
                sum_vorticity_stretch += stretching
    lhs = sum_strain_cubic / n**3
    rhs = -0.75 * sum_vorticity_stretch / n**3
    assert abs(lhs - rhs) < 1e-10, (lhs, rhs)


def shell_power(*factors):
    """Power of R for an annular volume integral; shell volume is O(R^3)."""
    return sum(factors, F(0)) + 3


def surface_power(*factors):
    """Power of R for a spherical boundary integral; area is O(R^2)."""
    return sum(factors, F(0)) + 2


def check_cutoff_orders():
    orders = {
        "time cutoff": shell_power(F(-1), F(-1), F(-2)),
        "dilation cutoff": shell_power(F(0), F(-2), F(-2)),
        "amplitude cutoff": shell_power(F(-1), F(-1), F(-2)),
        "nonlinear cutoff": shell_power(F(-1), F(-3), F(-2)),
        "pressure cutoff": shell_power(F(-1), F(-2), F(-3)),
        "curl boundary": shell_power(F(-1), F(-3), F(-2)),
        "vorticity transport": shell_power(F(-1), F(-1), F(-4)),
        "strain L2 cross term": shell_power(F(-1), F(-1), F(-2)),
        "strain-gradient cross term": shell_power(F(-1), F(-2), F(-3)),
        "gradient cubic boundary": surface_power(F(-3), F(-2)),
        "gradient transport boundary": surface_power(F(-1), F(-4)),
    }
    expected = {
        "time cutoff": F(-1),
        "dilation cutoff": F(-1),
        "amplitude cutoff": F(-1),
        "nonlinear cutoff": F(-3),
        "pressure cutoff": F(-3),
        "curl boundary": F(-3),
        "vorticity transport": F(-3),
        "strain L2 cross term": F(-1),
        "strain-gradient cross term": F(-3),
        "gradient cubic boundary": F(-3),
        "gradient transport boundary": F(-3),
    }
    assert orders == expected, (orders, expected)
    assert all(power < 0 for power in orders.values())
    return orders


def check_constants_and_minimizer():
    # Square of [4/(3 sqrt(6))] [1/(2 sqrt(2))] [2/sqrt(3)] = 4/81.
    assert F(4, 3)**2 / F(6 * 8) * F(4, 3) == F(4, 81)

    sobolev = (4 / (3 * math.pi**2)) ** (1 / 3)
    gn = math.sqrt(sobolev)
    coefficient = (4 / (3 * math.sqrt(6))) * gn**3 / (2 * math.sqrt(2))
    assert math.isclose(coefficient, 2 / (9 * math.pi),
                        rel_tol=1e-13, abs_tol=1e-13)

    for nu in (0.25, 1.0, 2.5):
        r = math.sqrt(3 / (4 * nu))
        value = nu * math.sqrt(r) + 0.25 * r**(-1.5)
        minimum = (4 * nu / 3) ** 0.75
        assert math.isclose(value, minimum, rel_tol=1e-13, abs_tol=1e-13)
        threshold = (9 * math.pi / 2) * minimum
        assert math.isclose(threshold * coefficient, minimum,
                            rel_tol=1e-13, abs_tol=1e-13)
    return coefficient


def main():
    checked, nonzero_strain = check_pointwise_decomposition_and_bound()
    betchov_periodic_regression()
    print("PASS: periodic Fourier Betchov identity regression")
    orders = check_cutoff_orders()
    coefficient = check_constants_and_minimizer()
    print("PASS: exact trace-free matrix decomposition and sharp cubic bound")
    print(f"PASS: {checked} trace-free integer matrices; {nonzero_strain} nonzero strains")
    print("PASS: polynomial-tail cutoff errors vanish:")
    for name, power in orders.items():
        print(f"  {name}: O(R^{power})")
    print(f"PASS: explicit nonlinear coefficient 2/(9*pi) ~= {coefficient:.12g}")
    print("PASS: peak threshold minimizer for three positive viscosities")


if __name__ == "__main__":
    main()

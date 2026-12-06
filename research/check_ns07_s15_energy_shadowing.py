#!/usr/bin/env python3
"""Exact-rational checks for one-sided strain and DSS energy shadowing."""
from fractions import Fraction as Q
from itertools import product
import random


def symmetrize(matrix):
    return [[(matrix[i][j] + matrix[j][i]) / 2 for j in range(3)]
            for i in range(3)]


def quadratic(vector, matrix):
    return sum(vector[i] * matrix[i][j] * vector[j]
               for i in range(3) for j in range(3))


def frobenius_sq(matrix):
    return sum(matrix[i][j] * matrix[i][j]
               for i in range(3) for j in range(3))


def check_quadratic_symmetrization():
    rng = random.Random(20261206)
    for _ in range(5000):
        matrix = [[Q(rng.randint(-8, 8), rng.randint(1, 7))
                   for _ in range(3)] for _ in range(3)]
        vector = [Q(rng.randint(-5, 5), rng.randint(1, 5))
                  for _ in range(3)]
        strain = symmetrize(matrix)
        assert quadratic(vector, matrix) == quadratic(vector, strain)
        assert frobenius_sq(strain) <= frobenius_sq(matrix)
    return 5000


def check_tracefree_compression_bound():
    cases = 0
    for a, b in product(range(-100, 101), repeat=2):
        eigenvalues = (Q(a), Q(b), Q(-a - b))
        compression = max(Q(0), -min(eigenvalues))
        norm_sq = sum(value * value for value in eigenvalues)
        assert 3 * compression * compression <= 2 * norm_sq
        cases += 1
    eigenvalues = (Q(-2), Q(1), Q(1))
    compression = -min(eigenvalues)
    norm_sq = sum(value * value for value in eigenvalues)
    assert 3 * compression * compression == 2 * norm_sq
    assert max(eigenvalues) == 1 and compression == 2
    return cases


def check_finite_q_exponents_and_young():
    for q in (Q(2), Q(5, 2), Q(3), Q(4), Q(6), Q(8)):
        theta = Q(3, 2) / q
        r = 2 * q / (q - 1)
        assert 0 < theta < 1
        assert 1 / r == (1 - theta) / 2 + theta / 6
        assert 1 / (1 - theta) == 2 * q / (2 * q - 3)
        assert theta / (1 - theta) == 3 / (2 * q - 3)
        assert 2 * theta / (1 - theta) == 6 / (2 * q - 3)

    q_critical = Q(3, 2)
    theta_critical = Q(3, 2) / q_critical
    r_critical = 2 * q_critical / (q_critical - 1)
    assert theta_critical == 1 and r_critical == 6

    # Exact equality case for A*Y^(1-theta)*D^theta <= nu*D/4 + C*Y.
    a, y, d, nu = Q(2), Q(16), Q(81), Q(4)
    lhs = a * Q(2) * Q(27)  # y^(1/4) * d^(3/4) * a
    rhs = nu * d / 4 + Q(27, 4) * a**4 * y / nu**3
    assert lhs == rhs
    return 6


def check_similarity_physical_scaling():
    velocity_exponent = Q(-1, 2)
    volume_exponent = Q(3, 2)
    gradient_velocity_exponent = Q(-1)
    time_exponent = Q(1)
    assert 2 * velocity_exponent + volume_exponent == Q(1, 2)
    assert (2 * gradient_velocity_exponent + volume_exponent
            + time_exponent == Q(1, 2))

    T = Q(4)
    exp_minus_s = Q(1, 9)
    tau = T * exp_minus_s
    physical_factor = Q(2) * Q(1, 3)
    assert physical_factor * physical_factor == tau
    return 3


def main():
    matrix_cases = check_quadratic_symmetrization()
    eigen_cases = check_tracefree_compression_bound()
    q_cases = check_finite_q_exponents_and_young()
    scaling_cases = check_similarity_physical_scaling()
    print(f"PASS: {matrix_cases} exact matrix/vector checks")
    print(f"PASS: {eigen_cases} trace-free eigenvalue triples plus sharp equality")
    print(f"PASS: {q_cases} finite-q/Young checks")
    print(f"PASS: {scaling_cases} similarity/physical scaling checks")


if __name__ == "__main__":
    main()

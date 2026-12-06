#!/usr/bin/env python3
"""Exact-rational algebra checks for NS-07-S15."""
from fractions import Fraction
from itertools import product
import random


def symmetrize(matrix):
    return [
        [(matrix[i][j] + matrix[j][i]) / 2 for j in range(3)]
        for i in range(3)
    ]


def quadratic(vector, matrix):
    return sum(
        vector[i] * matrix[i][j] * vector[j]
        for i in range(3)
        for j in range(3)
    )


def frobenius_sq(matrix):
    return sum(
        matrix[i][j] * matrix[i][j]
        for i in range(3)
        for j in range(3)
    )



def test_physical_energy_scaling():
    # w = tau^(-1/2) v and dx = tau^(3/2) dy.
    velocity_exponent = Fraction(-1, 2)
    volume_exponent = Fraction(3, 2)
    gradient_velocity_exponent = Fraction(-1, 1)
    time_exponent = Fraction(1, 1)
    assert 2 * velocity_exponent + volume_exponent == Fraction(1, 2)
    assert 2 * gradient_velocity_exponent + volume_exponent + time_exponent == Fraction(1, 2)


def main():
    rng = random.Random(20261206)

    # v^T A v = v^T sym(A) v, and symmetrization contracts Frobenius norm.
    for _ in range(5000):
        matrix = [
            [Fraction(rng.randint(-8, 8), rng.randint(1, 7)) for _ in range(3)]
            for _ in range(3)
        ]
        vector = [
            Fraction(rng.randint(-5, 5), rng.randint(1, 5))
            for _ in range(3)
        ]
        strain = symmetrize(matrix)
        assert quadratic(vector, matrix) == quadratic(vector, strain)
        assert frobenius_sq(strain) <= frobenius_sq(matrix)

    # Exhaust all integer trace-free diagonal spectra in this box.
    triples = 0
    for a, b in product(range(-100, 101), repeat=2):
        eigenvalues = (Fraction(a), Fraction(b), Fraction(-a - b))
        compression = max(Fraction(0), -min(eigenvalues))
        norm_sq = sum(value * value for value in eigenvalues)
        assert 3 * compression * compression <= 2 * norm_sq
        triples += 1

    # Sharp equality and the sign witness S = diag(-2, 1, 1).
    eigenvalues = (Fraction(-2), Fraction(1), Fraction(1))
    compression = -min(eigenvalues)
    norm_sq = sum(value * value for value in eigenvalues)
    assert 3 * compression * compression == 2 * norm_sq
    assert max(eigenvalues) == 1 and compression == 2

    print("PASS: exact skew-part cancellation in 5,000 rational matrix/vector samples")
    print("PASS: symmetric-part Frobenius contraction in 5,000 rational samples")
    print(f"PASS: sharp trace-free compression bound in {triples:,} rational eigenvalue triples")
    print("PASS: equality witness diag(-2, 1, 1) and wrong-sign counterexample")
    test_physical_energy_scaling()
    print("PASS: physical L2 and dissipation scaling exponents")
    print("SCOPE: finite-dimensional algebra only; no PDE inequality or blow-up is certified")


if __name__ == "__main__":
    main()

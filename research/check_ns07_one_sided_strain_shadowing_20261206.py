#!/usr/bin/env python3
"""Exact-rational algebra checks for NS-07-S15."""
from fractions import Fraction
from itertools import product
import random


def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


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
    # w = tau^(-1/2) v, dx = tau^(3/2) dy, and dt = tau ds.
    velocity_exponent = Fraction(-1, 2)
    volume_exponent = Fraction(3, 2)
    gradient_velocity_exponent = Fraction(-1, 1)
    time_exponent = Fraction(1, 1)
    require(
        2 * velocity_exponent + volume_exponent == Fraction(1, 2),
        "physical L2 energy exponent",
    )
    require(
        2 * gradient_velocity_exponent + volume_exponent + time_exponent
        == Fraction(1, 2),
        "integrated physical dissipation exponent",
    )

    # s = log(T/tau), hence tau^(1/2) = T^(1/2) exp(-s/2).
    T = Fraction(4, 1)
    exp_minus_s = Fraction(1, 9)
    tau = T * exp_minus_s
    sqrt_T = Fraction(2, 1)
    sqrt_exp_minus_s = Fraction(1, 3)
    physical_factor = sqrt_T * sqrt_exp_minus_s
    require(physical_factor * physical_factor == tau, "missing T^(1/2) factor")


def test_finite_q_exponents():
    for q in (Fraction(2), Fraction(5, 2), Fraction(3), Fraction(4), Fraction(6), Fraction(8)):
        theta = Fraction(3, 2) / q
        r = 2 * q / (q - 1)
        require(0 < theta < 1, "finite-q interpolation range")
        require(
            1 / r == (1 - theta) / 2 + theta / 6,
            "finite-q L2-L6 interpolation identity",
        )
        require(
            1 / (1 - theta) == 2 * q / (2 * q - 3),
            "finite-q strain power",
        )
        require(
            theta / (1 - theta) == 3 / (2 * q - 3),
            "finite-q viscosity power",
        )
        require(
            2 * theta / (1 - theta) == 6 / (2 * q - 3),
            "finite-q Sobolev constant power",
        )

    q_critical = Fraction(3, 2)
    theta_critical = Fraction(3, 2) / q_critical
    r_critical = 2 * q_critical / (q_critical - 1)
    require(theta_critical == 1 and r_critical == 6, "critical q=3/2 endpoint")

    # Exact equality in the q=2 Young bound with C_S=1 and theta=3/4.
    a, y, d, nu = Fraction(2), Fraction(16), Fraction(81), Fraction(4)
    lhs = a * Fraction(2) * Fraction(27)  # y^(1/4) d^(3/4)
    rhs = nu * d / 4 + Fraction(27, 4) * a**4 * y / nu**3
    require(lhs == rhs, "q=2 Young constant equality witness")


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
        require(
            quadratic(vector, matrix) == quadratic(vector, strain),
            "skew-part cancellation",
        )
        require(
            frobenius_sq(strain) <= frobenius_sq(matrix),
            "symmetric-part Frobenius contraction",
        )

    # Exhaust all integer trace-free diagonal spectra in this box.
    triples = 0
    for a, b in product(range(-100, 101), repeat=2):
        eigenvalues = (Fraction(a), Fraction(b), Fraction(-a - b))
        compression = max(Fraction(0), -min(eigenvalues))
        norm_sq = sum(value * value for value in eigenvalues)
        require(
            3 * compression * compression <= 2 * norm_sq,
            "sharp trace-free compression bound",
        )
        triples += 1

    # Sharp equality and the sign witness S = diag(-2, 1, 1).
    eigenvalues = (Fraction(-2), Fraction(1), Fraction(1))
    compression = -min(eigenvalues)
    norm_sq = sum(value * value for value in eigenvalues)
    require(3 * compression * compression == 2 * norm_sq, "sharp equality")
    require(max(eigenvalues) == 1 and compression == 2, "wrong-sign witness")

    print("PASS: exact skew-part cancellation in 5,000 rational matrix/vector samples")
    print("PASS: symmetric-part Frobenius contraction in 5,000 rational samples")
    print(f"PASS: sharp trace-free compression bound in {triples:,} rational eigenvalue triples")
    print("PASS: equality witness diag(-2, 1, 1) and wrong-sign counterexample")
    test_physical_energy_scaling()
    print("PASS: physical L2 and dissipation scaling including T^(1/2)")
    test_finite_q_exponents()
    print("PASS: finite-q interpolation/Young exponents and q=2 equality witness")
    print("SCOPE: finite-dimensional algebra only; no PDE inequality or blow-up is certified")


if __name__ == "__main__":
    main()

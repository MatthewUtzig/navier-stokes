#!/usr/bin/env python3
"""Exact-rational regression for the weak-DSS weighted Cauchy--Schwarz step.

This checks finite-measure algebra only; it is not a PDE or certificate verifier.
"""
from fractions import Fraction
from itertools import product


def check_case(weights, values):
    assert len(weights) == len(values) and weights
    assert all(w > 0 for w in weights)
    assert all(v >= 0 for v in values)
    mass = sum(weights, Fraction(0))
    first = sum((w * v for w, v in zip(weights, values)), Fraction(0))
    second = sum((w * v * v for w, v in zip(weights, values)), Fraction(0))
    assert first * first <= mass * second
    return mass, first, second


def main():
    cases = 0
    atoms = [Fraction(0), Fraction(1, 7), Fraction(1, 2), Fraction(2), Fraction(9, 4)]
    weights = [Fraction(1, 3), Fraction(2, 5), Fraction(7, 4)]
    for vals in product(atoms, repeat=3):
        mass, first, second = check_case(weights, vals)
        # Endpoint specialization: M1 >= A implies M2 >= A^2/B.
        # Set A=M1 and B=total measure; verify the exact rational implication.
        A, B = first, mass
        if A:
            assert second >= A * A / B
        cases += 1
    # Include nonuniform weights and the zero-function boundary.
    for ws in product([Fraction(1, 5), Fraction(3, 7), Fraction(2)], repeat=3):
        check_case(list(ws), [Fraction(0), Fraction(3, 2), Fraction(5, 4)])
        cases += 1
    print(f"PASS: {cases} exact-rational weighted Cauchy-Schwarz cases")
    print("Scope: finite-measure algebra only; no PDE hypotheses or certificate checked.")


if __name__ == "__main__":
    main()

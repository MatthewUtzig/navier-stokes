#!/usr/bin/env python3
"""Exact-rational regression for finite-period mixed-norm integrability.

Checks discrete Hölder and the pointwise matrix contractions used in the
accompanying audit. It is not a Sobolev, PDE, Lean, or profile verifier.
"""
from fractions import Fraction as Q
from itertools import product


def check_time_holder(weights, a, b):
    period = sum(weights, Q(0))
    assert period > 0
    lhs = sum((w * x * y * y for w, x, y in zip(weights, a, b)), Q(0))
    a4 = sum((w * x**4 for w, x in zip(weights, a)), Q(0))
    b4 = sum((w * y**4 for w, y in zip(weights, b)), Q(0))
    # Holder for a,b,b,1: (int a b^2)^4 <= P (int a^4)(int b^4)^2.
    assert lhs**4 <= period * a4 * b4**2


def check_matrix_contractions(entries):
    g = [[entries[3 * i + j] for j in range(3)] for i in range(3)]
    s = [[(g[i][j] + g[j][i]) / 2 for j in range(3)] for i in range(3)]
    norm_g2 = sum((x * x for row in g for x in row), Q(0))
    norm_s2 = sum((x * x for row in s for x in row), Q(0))
    curl = (g[2][1] - g[1][2], g[0][2] - g[2][0], g[1][0] - g[0][1])
    curl2 = sum((x * x for x in curl), Q(0))
    assert norm_s2 <= norm_g2
    assert curl2 <= 2 * norm_g2


def main():
    cases = 0
    values = [Q(0), Q(1, 2), Q(1), Q(3, 2)]
    weight_sets = [
        [Q(1, 8), Q(1, 8), Q(1, 4)],
        [Q(1, 7), Q(2, 7), Q(4, 7)],
        [Q(1, 3), Q(1, 6), Q(1, 2)],
    ]
    vectors = list(product(values, repeat=3))
    for weights in weight_sets:
        for a in vectors:
            for b in vectors:
                check_time_holder(weights, a, b)
                cases += 1

    matrix_cases = 0
    matrix_values = [Q(-1), Q(0), Q(1)]
    for entries in product(matrix_values, repeat=9):
        check_matrix_contractions(entries)
        matrix_cases += 1

    assert Q(1, 4) + Q(1, 4) + Q(1, 4) + Q(1, 4) == 1
    assert Q(1, 4) + Q(1, 4) + Q(1, 4) == Q(3, 4)
    print(f"PASS: {cases} exact-rational finite-period Holder cases")
    print(f"PASS: {matrix_cases} exact-rational sym/curl contraction cases")
    print("Scope: finite-dimensional algebra only; no PDE or Sobolev proof.")


if __name__ == "__main__":
    main()

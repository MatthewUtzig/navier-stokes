#!/usr/bin/env python3
"""Exact-rational regression for finite-group DSS pressure-resonance algebra.

This checks matrix identities and parity selection only; it is not a PDE
profile verifier or a validated enclosure of a continuous coefficient field.
"""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import permutations, product
from math import comb


Matrix = tuple[tuple[Q, ...], ...]
Vector = tuple[Q, ...]


def matrix(rows) -> Matrix:
    return tuple(tuple(Q(x) for x in row) for row in rows)


def transpose(a: Matrix) -> Matrix:
    return tuple(tuple(a[i][j] for i in range(len(a))) for j in range(len(a)))


def matmul(a: Matrix, b: Matrix) -> Matrix:
    return tuple(
        tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
              for j in range(len(b[0])))
        for i in range(len(a))
    )


def add(a: Matrix, b: Matrix) -> Matrix:
    return tuple(tuple(x + y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def trace(a: Matrix) -> Q:
    return sum((a[i][i] for i in range(len(a))), Q(0))


def frobenius_sq(a: Matrix) -> Q:
    return sum((x * x for row in a for x in row), Q(0))


def signed_permutation_group() -> tuple[Matrix, ...]:
    group = []
    for permutation in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            rows = [[Q(0) for _ in range(3)] for _ in range(3)]
            for i, j in enumerate(permutation):
                rows[i][j] = Q(signs[i])
            group.append(tuple(tuple(row) for row in rows))
    return tuple(group)


def vector_mul(a: Matrix, x: Vector) -> Vector:
    return tuple(sum((a[i][j] * x[j] for j in range(3)), Q(0))
                 for i in range(3))


def real_part_complex_power_polynomial(degree: int) -> dict[tuple[int, int, int], Q]:
    """Re((x+i y)^degree), a homogeneous harmonic polynomial on R^3."""
    result = {}
    for j in range(degree // 2 + 1):
        result[(degree - 2 * j, 2 * j, 0)] = Q((-1) ** j * comb(degree, 2 * j))
    return result


def polynomial_laplacian(poly: dict[tuple[int, int, int], Q]):
    result: dict[tuple[int, int, int], Q] = {}
    for exponent, coefficient in poly.items():
        for axis in range(3):
            power = exponent[axis]
            if power < 2:
                continue
            target = list(exponent)
            target[axis] -= 2
            key = tuple(target)
            result[key] = result.get(key, Q(0)) + coefficient * power * (power - 1)
    return {key: value for key, value in result.items() if value}


def evaluate_polynomial(poly, x: Vector) -> Q:
    total = Q(0)
    for (a, b, c), coefficient in poly.items():
        total += coefficient * (x[0] ** a) * (x[1] ** b) * (x[2] ** c)
    return total


def check_group(group: tuple[Matrix, ...]) -> None:
    identity = matrix(((1, 0, 0), (0, 1, 0), (0, 0, 1)))
    inversion = matrix(((-1, 0, 0), (0, -1, 0), (0, 0, -1)))
    elements = set(group)
    assert len(group) == 48
    assert len(elements) == 48
    assert identity in elements
    assert inversion in elements
    for g in group:
        assert matmul(g, transpose(g)) == identity
    for g in group:
        for h in group:
            assert matmul(g, h) in elements


def check_trace_expansion(group: tuple[Matrix, ...]) -> None:
    a = matrix(((Q(1, 2), -2, Q(3, 5)),
                (Q(2, 7), Q(-1, 3), 4),
                (-3, Q(5, 4), Q(2, 9))))
    b = matrix(((2, Q(1, 5), -1),
                (Q(-3, 8), 3, Q(2, 7)),
                (Q(4, 3), -2, Q(1, 6))))
    e = matrix(((Q(1, 7), Q(-2, 5), 1),
                (Q(3, 4), -1, Q(2, 9)),
                (Q(-1, 6), 2, Q(5, 8))))
    f = matrix(((Q(-2, 3), 1, Q(1, 8)),
                (Q(3, 7), Q(1, 4), -2),
                (1, Q(-5, 6), Q(2, 3))))
    for g in group:
        gt = transpose(g)
        ca = matmul(matmul(g, a), gt)
        cb = matmul(matmul(g, b), gt)
        assert trace(matmul(ca, cb)) == trace(matmul(a, b))
        lhs = trace(matmul(add(ca, e), add(cb, f))) - trace(matmul(a, b))
        rhs = (trace(matmul(e, cb)) + trace(matmul(ca, f))
               + trace(matmul(e, f)))
        assert lhs == rhs
        for x, y in ((e, cb), (ca, f), (e, f)):
            # |tr(XY)|^2 <= ||X||_F^2 ||Y||_F^2, checked exactly.
            assert trace(matmul(x, y)) ** 2 <= frobenius_sq(x) * frobenius_sq(y)


def check_odd_harmonic_projection(group: tuple[Matrix, ...]) -> int:
    points = (
        (Q(1, 2), Q(-2), Q(3, 5)),
        (Q(2), Q(3), Q(-1, 4)),
        (Q(0), Q(1), Q(1)),
        (Q(-3, 7), Q(5, 6), Q(2)),
    )
    checks = 0
    for degree in (1, 3, 5, 7, 9):
        polynomial = real_part_complex_power_polynomial(degree)
        assert not polynomial_laplacian(polynomial), f"degree {degree} polynomial is not harmonic"
        for point in points:
            projected_value = sum(
                (evaluate_polynomial(polynomial, vector_mul(transpose(g), point))
                 for g in group),
                Q(0),
            ) / len(group)
            assert projected_value == 0
            checks += 1
    return checks


def main() -> None:
    group = signed_permutation_group()
    check_group(group)
    check_trace_expansion(group)
    parity_checks = check_odd_harmonic_projection(group)
    print("PASS: signed-permutation group size=48; orthogonality and closure exact")
    print("PASS: conjugation trace invariance and three-term defect expansion exact")
    print("PASS: Frobenius trace bounds exact for all 48 group elements")
    print(f"PASS: odd harmonic parity projections={parity_checks} exact rational checks")


if __name__ == "__main__":
    main()

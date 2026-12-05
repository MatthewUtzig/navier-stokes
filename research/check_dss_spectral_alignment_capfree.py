#!/usr/bin/env python3
"""Exact-rational checks for the DSS spectral-alignment moment enclosure.

This validates algebraic identities and extremizing scalar moment laws. It
does not evaluate a Navier--Stokes profile or its unavailable certificate.
"""
from fractions import Fraction as F
from itertools import product


def pointwise_terms(eigenvalues, omega):
    l1, l2, l3 = (F(x) for x in eigenvalues)
    if not (l1 >= l2 >= l3 and l1 + l2 + l3 == 0):
        raise ValueError("eigenvalues must be ordered and trace-free")
    w = tuple(F(x) for x in omega)
    if len(w) != 3:
        raise ValueError("omega must have three components")
    norm2 = sum(x * x for x in w)
    delta = l1 * norm2 - sum(l * x * x for l, x in zip((l1, l2, l3), w))
    lhs = l1 * l1 * norm2
    stretch2 = sum((l * x) ** 2 for l, x in zip((l1, l2, l3), w))
    local_rhs = stretch2 + (-l3) * delta
    global_rhs = stretch2 + 2 * l1 * delta
    if delta < 0:
        raise AssertionError("alignment defect must be nonnegative")
    if -l3 > 2 * l1:
        raise AssertionError("trace-free eigenvalue cap failed")
    if lhs > local_rhs or local_rhs > global_rhs:
        raise AssertionError("pointwise spectral-alignment inequality failed")
    return lhs, delta, stretch2, local_rhs, global_rhs


def _transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def _matmul(left, right):
    return [
        [
            sum(left[i][k] * right[k][j] for k in range(len(right)))
            for j in range(len(right[0]))
        ]
        for i in range(len(left))
    ]


def _matvec(matrix, vector):
    return [sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix]


def _dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def check_pointwise_grid():
    triples = [
        (a, b, c)
        for a, b, c in product(range(-4, 5), repeat=3)
        if a + b + c == 0 and a >= b >= c
    ]
    directions = list(product(range(-2, 3), repeat=3))
    checked = 0
    for eigenvalues in triples:
        for omega in directions:
            pointwise_terms(eigenvalues, omega)
            checked += 1
    return checked


def check_orthogonal_conjugation():
    # Exact rational rotation in the first two coordinate directions.
    rotation = [
        [F(3, 5), -F(4, 5), F(0)],
        [F(4, 5), F(3, 5), F(0)],
        [F(0), F(0), F(1)],
    ]
    eigenvalues = (F(1), F(6, 7), F(-13, 7))
    diagonal = [
        [eigenvalues[0], F(0), F(0)],
        [F(0), eigenvalues[1], F(0)],
        [F(0), F(0), eigenvalues[2]],
    ]
    strain = _matmul(_matmul(rotation, diagonal), _transpose(rotation))
    omega = _matvec(rotation, [F(0), F(1), F(0)])
    strain_omega = _matvec(strain, omega)
    norm2 = _dot(omega, omega)
    delta = eigenvalues[0] * norm2 - _dot(omega, strain_omega)
    lhs = eigenvalues[0] ** 2 * norm2
    stretch2 = _dot(strain_omega, strain_omega)
    assert delta >= 0
    assert lhs <= stretch2 + (-eigenvalues[2]) * delta
    assert lhs <= stretch2 + 2 * eigenvalues[0] * delta


def check_sharp_family():
    epsilon = F(1, 7)
    eigenvalues = (F(1), F(1) - epsilon, F(-2) + epsilon)
    lhs, delta, stretch2, local_rhs, global_rhs = pointwise_terms(
        eigenvalues, (0, 1, 0)
    )
    assert delta == epsilon
    assert lhs == local_rhs
    assert -eigenvalues[2] == 2 - epsilon
    assert global_rhs > local_rhs

    # The global coefficient 2 is approached as epsilon tends to zero.
    tiny = F(1, 10000)
    near = (F(1), F(1) - tiny, F(-2) + tiny)
    _, d_near, _, local_near, global_near = pointwise_terms(near, (0, 1, 0))
    assert d_near == tiny
    assert global_near - local_near == tiny * tiny


def root_inequality_holds(C, E, x):
    """Exact test of x^2 <= C + 2*x*sqrt(E), for rational x >= 0."""
    C, E, x = F(C), F(E), F(x)
    if C < 0 or E < 0 or x < 0:
        raise ValueError("C, E, and x must be nonnegative")
    gap = x * x - C
    return gap <= 0 or gap * gap <= 4 * x * x * E


def check_cap_free_quadratic_reduction():
    # These straddle the exact positive roots sqrt(E)+sqrt(C+E).
    assert root_inequality_holds(3, 4, F(9, 2))
    assert not root_inequality_holds(3, 4, 5)
    assert root_inequality_holds(0, 1, 2)
    assert not root_inequality_holds(0, 1, 3)
    assert root_inequality_holds(1, 0, 1)
    assert not root_inequality_holds(1, 0, 2)
    assert root_inequality_holds(9, 16, 9)
    assert not root_inequality_holds(9, 16, 10)


def check_cap_consistency():
    checked = 0
    triples = [
        (a, b, c)
        for a, b, c in product(range(-4, 5), repeat=3)
        if a + b + c == 0 and a >= b >= c
    ]
    for eigenvalues in triples:
        l1, l2, l3 = map(F, eigenvalues)
        M = l1  # trace-free ordering guarantees l1 >= 0
        for omega in product(range(-2, 3), repeat=3):
            _, delta, _, _, _ = pointwise_terms(eigenvalues, omega)
            norm2 = sum(F(x) ** 2 for x in omega)
            assert delta <= 3 * M * norm2
            if norm2:
                assert delta * delta / norm2 <= 3 * M * delta
            checked += 1
    return checked


def moment_tail_bounds(M, c, kappa, Q):
    M, c, kappa, Q = map(F, (M, c, kappa, Q))
    if not (0 <= c < kappa <= M and Q >= kappa * kappa):
        raise ValueError("require 0 <= c < kappa <= M and Q >= kappa^2")
    denominator = Q - 2 * c * kappa + c * c
    assert denominator > 0
    support = (kappa - c) / (M - c)
    second_moment = (kappa - c) ** 2 / denominator
    return support, second_moment


def extremizing_two_point_law(M, c, kappa, Q):
    M, c, kappa, Q = map(F, (M, c, kappa, Q))
    q_star = c * c + (kappa - c) * (M + c)
    if Q >= q_star:
        upper_atom = M
        upper_mass = (kappa - c) / (M - c)
        actual_second_moment = q_star
    else:
        upper_atom = c + (Q - 2 * c * kappa + c * c) / (kappa - c)
        upper_mass = (kappa - c) / (upper_atom - c)
        actual_second_moment = Q
    return q_star, upper_atom, upper_mass, actual_second_moment


def check_moment_bound_optimality():
    support, second = moment_tail_bounds(5, 1, 3, 10)
    assert support == F(1, 2)
    assert second == F(4, 5)
    q_star, atom, mass, actual_q = extremizing_two_point_law(5, 1, 3, 10)
    assert q_star == 13 and atom == F(7, 2)
    assert mass == F(4, 5) and actual_q == 10
    checked = 0
    for M in (F(2), F(3), F(5)):
        for c in (F(0), F(1, 2), F(1)):
            if c >= M:
                continue
            span = M - c
            for fraction in (F(1, 4), F(1, 2), F(3, 4), F(1)):
                kappa = c + fraction * span
                q_star = c * c + (kappa - c) * (M + c)
                for Q in (kappa * kappa, (kappa * kappa + q_star) / 2,
                          q_star, q_star + 1):
                    support, second = moment_tail_bounds(M, c, kappa, Q)
                    q_star_check, b, p, actual_q = extremizing_two_point_law(
                        M, c, kappa, Q
                    )
                    assert q_star_check == q_star
                    assert c < b <= M
                    assert 0 < p <= 1
                    assert c * (1 - p) + b * p == kappa
                    assert c * c * (1 - p) + b * b * p == actual_q
                    assert actual_q <= Q
                    assert p == max(support, second)
                    checked += 1
    return checked


def check_alignment_mean_identity():
    nu, A, B, D = F(2), F(3), F(4), F(1)
    kappa = (nu * A + B / 4 + D) / B
    weaker = F(1, 4) + nu * A / B
    assert kappa == 2
    assert kappa == weaker + D / B


def cap_free_profile_compatibility_holds(nu, A, B, D, C, E):
    """Exact test of (nu*A+B/4+D)^2/B <= (sqrt(C+E)+sqrt(E))^2."""
    nu, A, B, D, C, E = map(F, (nu, A, B, D, C, E))
    if nu <= 0 or A < 0 or B <= 0 or D < 0 or C < 0 or E < 0:
        raise ValueError("require nu>0, B>0, and nonnegative profile observables")
    numerator = nu * A + B / 4 + D
    gap = numerator * numerator / B - C - 2 * E
    return gap <= 0 or gap * gap <= 4 * E * (C + E)


def check_profile_compatibility():
    assert cap_free_profile_compatibility_holds(2, 3, 4, 1, 3, 4)
    # Exact equality: numerator=2, B=1, C=0, E=1.
    assert cap_free_profile_compatibility_holds(1, F(1, 4), 1, F(3, 2), 0, 1)
    assert not cap_free_profile_compatibility_holds(2, 3, 4, 1, 1, 0)
    return 3


def main():
    pointwise_count = check_pointwise_grid()
    cap_count = check_cap_consistency()
    check_orthogonal_conjugation()
    check_sharp_family()
    check_cap_free_quadratic_reduction()
    moment_count = check_moment_bound_optimality()
    check_alignment_mean_identity()
    compatibility_count = check_profile_compatibility()
    print("DSS spectral-alignment cap-free enclosure: exact-rational checks passed")
    print(f"pointwise ordered-eigenvalue/direction cases: {pointwise_count}")
    print(f"cap-consistency cases: {cap_count}")
    print(f"moment-extremizer cases: {moment_count}")
    print(f"cap-free profile compatibility cases: {compatibility_count}")
    print("orthogonal conjugation, sharpness, root reduction, and alignment mean: passed")


if __name__ == "__main__":
    main()

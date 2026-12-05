#!/usr/bin/env python3
"""Exact-rational regression for the optimal two-moment tail bound.

The checker verifies the algebraic extremizer and rational parameter cases.
The general optimality proof is given in OPTIMAL_TWO_MOMENT_STRAIN_SUPERLEVEL_BOUND.md.
It does not verify a Navier–Stokes profile or a numerical certificate.
"""
from fractions import Fraction as F


def validate(kappa, c, Q, M=None):
    if not (F(0) <= c < kappa):
        raise ValueError("require 0 <= c < kappa")
    if Q < kappa * kappa:
        raise ValueError("second moment contradicts Jensen")
    if M is not None and not (kappa <= M and c < M):
        raise ValueError("require c < kappa <= M")


def support_bound(kappa, c, M):
    validate(kappa, c, kappa * kappa, M)
    return (kappa - c) / (M - c)


def second_moment_bound(kappa, c, Q):
    validate(kappa, c, Q)
    return (kappa - c) ** 2 / (Q - 2 * c * kappa + c * c)


def optimal_bound(kappa, c, Q, M=None):
    validate(kappa, c, Q, M)
    p2 = second_moment_bound(kappa, c, Q)
    if M is None:
        return p2
    return max(support_bound(kappa, c, M), p2)


def extremizer(kappa, c, Q, M=None):
    p = optimal_bound(kappa, c, Q, M)
    x = c + (kappa - c) / p
    return p, x


def two_point_moments(kappa, c, p):
    if not (F(0) < p <= F(1)):
        raise ValueError("require 0 < p <= 1")
    x = c + (kappa - c) / p
    mean = (1 - p) * c + p * x
    second = (1 - p) * c * c + p * x * x
    return mean, second, x


def minimum_second_moment_at_tail(kappa, c, p):
    if not (F(0) < p <= F(1)):
        raise ValueError("require 0 < p <= 1")
    a = kappa - c
    return 2 * c * kappa - c * c + a * a / p


def check_case(kappa, c, Q, M=None):
    validate(kappa, c, Q, M)
    p = optimal_bound(kappa, c, Q, M)
    mean, second, x = two_point_moments(kappa, c, p)
    assert mean == kappa
    assert second <= Q
    assert x > c
    if M is not None:
        assert x <= M
        assert p >= support_bound(kappa, c, M)
    assert p >= second_moment_bound(kappa, c, Q)
    assert p <= 1
    assert second == minimum_second_moment_at_tail(kappa, c, p)
    return p, x, second


def check_parameter_grid():
    cases = 0
    for M_int in range(1, 5):
        M = F(M_int)
        for denominator in range(2, 6):
            for numerator in range(1, denominator + 1):
                kappa = M * F(numerator, denominator)
                for c_fraction in (F(0), F(1, 4), F(1, 2), F(3, 4)):
                    c = kappa * c_fraction
                    for excess in (F(0), F(1, 20), F(1, 4), F(1), M * M):
                        Q = kappa * kappa + excess
                        check_case(kappa, c, Q, M)
                        check_case(kappa, c, Q, None)
                        cases += 1
    assert cases > 1000
    return cases


def check_regimes():
    k, c, M = F(3, 4), F(1, 4), F(4)

    # Support-cap dominated: the extremal upper atom is exactly M.
    p_m = support_bound(k, c, M)
    p_q_loose = second_moment_bound(k, c, F(10))
    assert p_m == F(2, 15)
    assert p_q_loose == F(4, 155)
    p, x, second = check_case(k, c, F(10), M)
    assert p == p_m and x == M and second == F(35, 16)

    # Second-moment dominated: the second moment is exactly saturated.
    p_q = second_moment_bound(k, c, F(1))
    assert p_q == F(4, 11) and p_q > p_m
    p, x, second = check_case(k, c, F(1), M)
    assert p == F(4, 11) and x == F(13, 8) and second == 1

    # Tie: both the support and second-moment constraints are saturated.
    q_tie = F(35, 16)
    assert second_moment_bound(k, c, q_tie) == p_m
    p, x, second = check_case(k, c, q_tie, M)
    assert p == p_m and x == M and second == q_tie

    # Zero variance: X=kappa almost surely.
    p, x, second = check_case(k, c, k * k, M)
    assert p == 1 and x == k and second == k * k

    # At c=0 the second-moment term reduces to E[X]^2/E[X^2].
    assert second_moment_bound(k, F(0), F(1)) == k * k

    # No global cap: the Cantelli term alone is sharp.
    p, x, second = check_case(k, c, F(1), None)
    assert p == F(4, 11) and x == F(13, 8) and second == 1


def check_below_optimum_is_infeasible():
    k, c, M, Q = F(3, 4), F(1, 4), F(4), F(1)
    p_star = optimal_bound(k, c, Q, M)
    p_m = support_bound(k, c, M)
    for j in range(1, 20):
        p = p_star * F(j, 20)
        assert p < p_star
        if p < p_m:
            continue  # violates the support-cap mean bound
        assert minimum_second_moment_at_tail(k, c, p) > Q


def check_invalid_inputs():
    invalid = (
        (F(3, 4), F(-1, 4), F(1), F(4)),
        (F(3, 4), F(3, 4), F(1), F(4)),
        (F(3, 4), F(1, 4), F(1, 2), F(4)),
        (F(3, 4), F(1, 4), F(1), F(1, 2)),
    )
    for args in invalid:
        try:
            optimal_bound(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("incompatible moment constraints accepted")


def main():
    cases = check_parameter_grid()
    check_regimes()
    check_below_optimum_is_infeasible()
    check_invalid_inputs()
    print(f"PASS: {cases} exact-rational parameter combinations")
    print("PASS: support-dominated, moment-dominated, tie, and zero-variance cases")
    print("PASS: sharp two-point extremizers and no-cap case")
    print("PASS: no smaller tail probability is feasible from these moments")
    print("PASS: invalid hypotheses rejected")


if __name__ == "__main__":
    main()

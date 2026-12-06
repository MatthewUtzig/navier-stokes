#!/usr/bin/env python3
"""Exact-rational checks for the optimal L2 + homogeneous H^-1 residual split."""
from fractions import Fraction as Q
from itertools import product


def norm_sq(vector):
    return sum(value * value for value in vector)


def optimal_split(vector, rho, epsilon, viscosity):
    denominator = 2 * epsilon + viscosity * rho
    f2 = tuple((2 * epsilon / denominator) * value for value in vector)
    fm1 = tuple((viscosity * rho / denominator) * value for value in vector)
    return f2, fm1


def split_cost(f2, fm1, rho, epsilon, viscosity):
    return (norm_sq(f2) / (2 * epsilon)
            + norm_sq(fm1) / (viscosity * rho))


def check_optimal_split():
    cases = 0
    amplitudes = (Q(2, 3), Q(-5, 7), Q(11, 13))
    for rho, epsilon, viscosity in product(
        (Q(1, 9), Q(1, 4), Q(1), Q(4), Q(9)),
        (Q(1, 3), Q(1), Q(2)),
        (Q(1, 2), Q(3), Q(5)),
    ):
        denominator = 2 * epsilon + viscosity * rho
        f2, fm1 = optimal_split(amplitudes, rho, epsilon, viscosity)
        assert tuple(f2[i] + fm1[i] for i in range(3)) == amplitudes
        actual = split_cost(f2, fm1, rho, epsilon, viscosity)
        expected = norm_sq(amplitudes) / denominator
        assert actual == expected

        # Test an arbitrary alternative split and the exact square gap.
        arbitrary_f2 = tuple(
            f2[i] + Q(i + 1, 17) for i in range(3)
        )
        arbitrary_fm1 = tuple(
            amplitudes[i] - arbitrary_f2[i] for i in range(3)
        )
        arbitrary_cost = split_cost(
            arbitrary_f2, arbitrary_fm1, rho, epsilon, viscosity
        )
        gap = (
            denominator / (2 * epsilon * viscosity * rho)
            * norm_sq(tuple(arbitrary_f2[i] - f2[i] for i in range(3)))
        )
        assert arbitrary_cost == expected + gap
        assert gap >= 0
        cases += 1
    return cases


def check_low_and_high_frequency_limits():
    vector = (Q(3, 2), Q(-7, 5))
    epsilon, viscosity = Q(2), Q(3)

    low_rho = Q(1, 10**8)
    f2_low, fm1_low = optimal_split(vector, low_rho, epsilon, viscosity)
    assert all(abs(float(f2_low[i] - vector[i])) < 1e-7 for i in range(2))
    assert all(abs(float(fm1_low[i])) < 1e-7 for i in range(2))

    high_rho = Q(10**8)
    f2_high, fm1_high = optimal_split(vector, high_rho, epsilon, viscosity)
    assert all(abs(float(f2_high[i])) < 1e-7 for i in range(2))
    assert all(abs(float(fm1_high[i] - vector[i])) < 1e-7 for i in range(2))
    return 2


def main():
    cases = check_optimal_split()
    limits = check_low_and_high_frequency_limits()
    print(f"PASS: {cases} exact-rational optimality and square-gap cases")
    print(f"PASS: {limits} low/high frequency limiting cases")


if __name__ == "__main__":
    main()

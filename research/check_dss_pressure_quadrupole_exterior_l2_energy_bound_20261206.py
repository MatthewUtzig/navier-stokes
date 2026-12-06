#!/usr/bin/env python3
"""Exact-rational regression checks for the pressure quadrupole exterior L2 bound."""
from fractions import Fraction as Q


def require(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)


def check_angular_and_radial_coefficients() -> None:
    a2_over_pi = Q(8, 15)
    aw2_over_pi = Q(4, 3)
    bracket_over_pi = 5 * a2_over_pi + 4 * aw2_over_pi
    require(bracket_over_pi == 8, "angular bracket coefficient")

    angular_coefficient_times_pi = Q(9, 16) * bracket_over_pi
    require(angular_coefficient_times_pi == Q(9, 2), "angular L2 coefficient")

    radial_factor = Q(1, 5)
    exterior_coefficient_times_pi = angular_coefficient_times_pi * radial_factor
    require(exterior_coefficient_times_pi == Q(9, 10), "exterior radial coefficient")

    energy_coefficient_squared_times_pi = exterior_coefficient_times_pi * Q(2, 3)
    require(energy_coefficient_squared_times_pi == Q(3, 5), "PSD energy coefficient")


def check_psd_anisotropy_bound() -> None:
    values = (Q(0), Q(1, 7), Q(1, 3), Q(1), Q(5, 2), Q(7))
    for a in values:
        for b in values:
            for c in values:
                trace = a + b + c
                traceless_norm_sq = a * a + b * b + c * c - trace * trace / 3
                require(traceless_norm_sq >= 0, "nonnegative traceless norm")
                require(
                    traceless_norm_sq <= Q(2, 3) * trace * trace,
                    "PSD anisotropy upper bound",
                )

    trace = Q(1)
    traceless_norm_sq = Q(1) - trace * trace / 3
    require(traceless_norm_sq == Q(2, 3), "rank-one sharpness")


def check_c19_specialization() -> None:
    values = (Q(0), Q(1, 5), Q(1), Q(7, 3))
    for a in values:
        for c in values:
            delta = c - a
            trace = 2 * a + c
            traceless_norm_sq = Q(2, 3) * delta * delta
            general_bound_sq = Q(2, 3) * trace * trace
            require(traceless_norm_sq <= general_bound_sq, "C19 norm specialization")
            require(abs(delta) <= trace, "C19 anisotropy energy bound")

    a, c = Q(0), Q(3, 2)
    require(abs(c - a) == 2 * a + c, "C19 sharpness")


def check_sample_traceless_matrices() -> None:
    matrices = (
        ((Q(1), Q(0), Q(0)), (Q(0), Q(-1), Q(0)), (Q(0), Q(0), Q(0))),
        ((Q(0), Q(1), Q(0)), (Q(1), Q(0), Q(0)), (Q(0), Q(0), Q(0))),
        ((Q(2), Q(1), Q(0)), (Q(1), Q(-1), Q(0)), (Q(0), Q(0), Q(-1))),
    )
    for matrix in matrices:
        trace = sum(matrix[i][i] for i in range(3))
        require(trace == 0, "sample matrix tracelessness")
        frobenius_sq = sum(
            matrix[i][j] * matrix[i][j]
            for i in range(3)
            for j in range(3)
        )
        fourth_moment_over_pi = Q(8, 15) * frobenius_sq
        require(fourth_moment_over_pi >= 0, "sample fourth moment")


def main() -> None:
    check_angular_and_radial_coefficients()
    check_psd_anisotropy_bound()
    check_c19_specialization()
    check_sample_traceless_matrices()
    print("PASS: exact quadrupole angular coefficient 9/(2*pi)")
    print("PASS: exact exterior L2 coefficient 9/(10*pi)")
    print("PASS: sharp PSD energy coefficient 3/(5*pi)")
    print("PASS: C19 specialization and off-diagonal regression cases")


if __name__ == "__main__":
    main()

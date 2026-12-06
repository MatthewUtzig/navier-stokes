#!/usr/bin/env python3
"""Exact-rational scaling regression for NS-10-S4."""
from fractions import Fraction


def main() -> None:
    p = Fraction(5, 3)
    theta_l1 = Fraction(1, 5)
    theta_l2 = Fraction(4, 5)
    assert theta_l1 + theta_l2 == 1
    assert theta_l1 * 1 + theta_l2 * Fraction(1, 2) == 1 / p

    # L1 growth e^(M t), L2 decay e^(-(nu*N^2-M/2)t).
    # Interpolation gives gamma = 4/5 nu*N^2 - 3/5 M.
    nu_coefficient = theta_l2
    M_coefficient = theta_l1 - theta_l2 / 2
    assert nu_coefficient == Fraction(4, 5)
    assert M_coefficient == Fraction(3, 5)

    # Initial critical norm ~ N; diffusion time ~ N^-2;
    # the time-integrated heat-model norm is ~ N^-1.
    initial_q_power = Fraction(1, 1)
    diffusion_time_power = Fraction(-2, 1)
    integrated_power = initial_q_power + diffusion_time_power
    assert integrated_power == -1

    print(
        "PASS: L1/L2 interpolation exponents, gamma coefficients, "
        "and N^-1 integrated high-frequency scaling."
    )


if __name__ == "__main__":
    main()

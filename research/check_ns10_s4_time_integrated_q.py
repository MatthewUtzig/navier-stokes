#!/usr/bin/env python3
"""Exact-rational scaling regression for NS-10-S4."""
from fractions import Fraction as F


def main() -> None:
    p = F(5, 3)
    theta_l1 = F(1, 5)
    theta_l2 = F(4, 5)
    assert theta_l1 + theta_l2 == 1
    assert theta_l1 * 1 + theta_l2 * F(1, 2) == 1 / p

    # L1 growth e^(M t), L2 decay e^(-(nu*N^2-M/2)t).
    # Interpolation gives decay exponent:
    # (4/5) nu*N^2 - (1/5 + 2/5) M.
    nu_coefficient = theta_l2
    M_coefficient = theta_l1 + theta_l2 / 2
    assert nu_coefficient == F(4, 5)
    assert M_coefficient == F(3, 5)

    # Initial critical norm ~ N; diffusion time ~ N^-2;
    # the time-integrated heat-model norm is ~ N^-1.
    initial_q_power = F(1, 1)
    diffusion_time_power = F(-2, 1)
    integrated_power = initial_q_power + diffusion_time_power
    assert integrated_power == -1

    print(
        "PASS: L1/L2 interpolation exponents, gamma coefficients, "
        "and N^-1 integrated high-frequency scaling."
    )


if __name__ == "__main__":
    main()

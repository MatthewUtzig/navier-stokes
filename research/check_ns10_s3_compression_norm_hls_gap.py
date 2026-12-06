#!/usr/bin/env python3
"""Exact-rational scaling regression for NS-10-S3.

Checks only the exponents in the two kinematic families. It does not verify
the Navier-Stokes equations, the HLS theorem, or any trajectory estimate.
"""
from fractions import Fraction


def main() -> None:
    # Long-slab family: L=N^2 and A~L^(-1/2).
    amp_N = Fraction(-1, 1)
    L_power_in_N = Fraction(2, 1)
    div_power = amp_N + L_power_in_N * Fraction(2, 5)
    q_power = amp_N + Fraction(1, 1) + L_power_in_N * Fraction(3, 5)
    assert div_power == Fraction(-1, 5)
    assert q_power == Fraction(6, 5)

    # Concentrated family: delta=epsilon^(3/4), A~eps^(-1) delta^(-1/2).
    gamma = Fraction(3, 4)
    radial_velocity_energy_ratio_power = Fraction(2, 1) - 2 * gamma
    compression_power = (
        Fraction(-1, 1)
        - gamma / 2
        + Fraction(8, 5)
        - gamma * Fraction(3, 5)
    )
    assert radial_velocity_energy_ratio_power == Fraction(1, 2)
    assert compression_power == Fraction(-9, 40)

    print(
        "PASS: long-slab exponents div=-1/5, q=6/5; "
        "concentrated compression exponent=-9/40; "
        "u_r energy correction exponent=1/2."
    )


if __name__ == "__main__":
    main()

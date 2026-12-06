#!/usr/bin/env python3
"""Exact power-counting regression for NS-10-S2.

This checks only the frequency exponents of the explicit stream-function
family.  It is not a numerical or analytic proof of the PDE statement.
"""
from fractions import Fraction


def main() -> None:
    # psi_N has amplitude A/N.
    psi_power = Fraction(-1, 1)

    # One z derivative creates the O(A) radial velocity.
    ur_power = psi_power + 1
    # The axial velocity has only an r derivative of psi_N.
    uz_power = psi_power

    # One further z derivative in omega_theta creates the O(A*N) term.
    q_power = ur_power + 1

    # Fixed support means L2 kinetic energy scales like the square
    # of the leading velocity amplitude; q's L^(5/3) norm scales
    # like its pointwise amplitude.
    energy_power = 2 * ur_power
    q_l53_power = q_power

    assert ur_power == 0
    assert uz_power == -1
    assert q_power == 1
    assert energy_power == 0
    assert q_l53_power == 1

    # Exact energy normalization therefore uses A_N = O(1),
    # leaving the q_N L^(5/3) growth at O(N).
    print(
        "PASS: psi ~ N^-1, u_r ~ N^0, u_z ~ N^-1, "
        "energy ~ N^0, and ||omega_theta/r||_(L5/3(R5)) ~ N^1."
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational regression for the zero-trace DSS -> ESS contradiction.

This checks scaling exponents only. It does not prove the profile PDE,
the phase-sphere Lipschitz estimate, the pressure kernel bound, ESS, or
profile existence.
"""
from fractions import Fraction as F


def main() -> None:
    # In dimension three, a uniform Lipschitz bound and
    # ||Z_R||_2^2 = O(R^-2) give ||Z_R||_infty = O(R^-2/5).
    dimension = 3
    trace_power = F(-2)
    sup_power = trace_power / (dimension + 2)
    assert sup_power == F(-2, 5)

    # W(R theta) = R^-1 Z_R, hence W = O(R^-7/5).
    velocity_power = F(-1) + sup_power
    assert velocity_power == F(-7, 5)

    # Radial L^3 tail: r^2 |W|^3 = O(r^-11/5), integrable at infinity.
    l3_radial_power = F(2) + 3 * velocity_power
    assert l3_radial_power == F(-11, 5)
    assert l3_radial_power < F(-1)

    # The pressure tail O(r^-12/5) lies in L^(3/2).
    pressure_power = F(-12, 5)
    pressure_l32_radial_power = F(2) + F(3, 2) * pressure_power
    assert pressure_l32_radial_power == F(-8, 5)
    assert pressure_l32_radial_power < F(-1)

    # The local kinetic-energy decay is tau^(2/5); local enstrophy
    # grows at most tau^-1/2, which is time-integrable.
    local_energy_power = F(1, 2) - F(1, 10)
    local_enstrophy_power = F(-1, 2)
    assert local_energy_power == F(2, 5)
    assert local_enstrophy_power > F(-1)

    # Original O(r^-1) profile bound gives L^6 on each similarity phase.
    l6_radial_power = F(2) - 6
    assert l6_radial_power == F(-4)
    assert l6_radial_power < F(-1)

    # The local ESS theorem gives a positive Hölder exponent alpha.
    # A fixed-profile velocity difference scales as tau^-1/2, while
    # the Hölder upper bound across a distance O(sqrt(tau)) is tau^(alpha/2).
    alpha = F(1, 2)  # any positive alpha works
    profile_difference_power = F(-1, 2)
    holder_difference_power = alpha / 2
    assert holder_difference_power > 0
    assert profile_difference_power < holder_difference_power

    # Navier--Stokes scaling: u=tau^-1/2 W(x/sqrt(tau)); L^3 is critical.
    velocity_l3_power = F(-1, 2) + F(3, 6)
    assert velocity_l3_power == 0

    print("PASS: zero-trace interpolation, L3/pressure tails, local-energy")
    print("      integrability, and the ESS Hölder-contradiction scaling.")


if __name__ == "__main__":
    main()

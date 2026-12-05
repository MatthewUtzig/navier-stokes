#!/usr/bin/env python3
"""Exact-rational scaling regression for the DSS zero-trace / local-ESS argument.

This checks exponent arithmetic only. It does not prove the profile PDE,
the log-annular H^-1 time-modulus lemma, the Riesz-kernel estimate, or ESS.
"""
from fractions import Fraction as F


def main() -> None:
    # Phase-sphere interpolation: time modulus |ds|^(1/5) gives an A^5
    # time window; angular Lipschitz control gives an A^2 spherical disk.
    time_holder = F(1, 5)
    time_window_power = 1 / time_holder
    angular_dimension = 2
    cylinder_power = time_window_power + angular_dimension
    mass_power = 2 + cylinder_power
    assert time_window_power == 5
    assert cylinder_power == 7
    assert mass_power == 9

    # S(R)=O(R^-2) implies ||Z_R||_infty=O(R^-2/9).
    trace_power = F(-2)
    sup_power = trace_power / mass_power
    assert sup_power == F(-2, 9)

    # W=R^-1 Z_R gives W=O(R^-11/9).
    velocity_power = F(-1) + sup_power
    assert velocity_power == F(-11, 9)

    # Radial L^3 tail: r^2 |W|^3 = O(r^-5/3), integrable.
    l3_radial_power = F(2) + 3 * velocity_power
    assert l3_radial_power == F(-5, 3)
    assert l3_radial_power < F(-1)

    # With |grad W|=O(r^-2), F=W tensor W has power -22/9
    # and grad F has power -29/9. The near Riesz-kernel term gains
    # one radial power, yielding q=O(r^-20/9).
    product_power = 2 * velocity_power
    grad_product_power = velocity_power + F(-2)
    pressure_power = grad_product_power + 1
    assert product_power == F(-22, 9)
    assert grad_product_power == F(-29, 9)
    assert pressure_power == F(-20, 9)

    # Radial L^(3/2) pressure tail is integrable.
    pressure_l32_radial_power = F(2) + F(3, 2) * pressure_power
    assert pressure_l32_radial_power == F(-4, 3)
    assert pressure_l32_radial_power < F(-1)

    # Original O(r^-1) profile bound gives L^6 on each phase.
    l6_radial_power = F(2) - 6
    assert l6_radial_power == F(-4)
    assert l6_radial_power < F(-1)

    # Local kinetic energy scales as tau^(1/2) R^(5/9),
    # with R=A/sqrt(tau), hence tau^(2/9).
    local_energy_power = F(1, 2) - F(5, 18)
    local_enstrophy_power = F(-1, 2)
    assert local_energy_power == F(2, 9)
    assert local_enstrophy_power > F(-1)

    # Critical L^3 velocity and L^(3/2) pressure are scale invariant.
    velocity_l3_power = F(-1, 2) + F(3, 6)
    pressure_l32_power = F(-1) + F(3, 3)
    assert velocity_l3_power == 0
    assert pressure_l32_power == 0

    # Profile difference tau^-1/2 contradicts any positive Hölder exponent
    # across points separated by O(sqrt(tau)).
    alpha = F(1, 2)
    profile_difference_power = F(-1, 2)
    holder_difference_power = alpha / 2
    assert holder_difference_power > 0
    assert profile_difference_power < holder_difference_power

    print("PASS: anisotropic interpolation, L3/pressure tails, local energy,")
    print("      critical scaling, and the ESS Hölder contradiction.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational scaling regression for fixed-phase DSS energy localization.

This checks exponent arithmetic only. It does not prove Arzela-Ascoli,
the log-annular time modulus, Bogovskii solvability, or the NS profile.
"""
from fractions import Fraction as F


def main() -> None:
    # Uniform 1/5-Hölder phase modulus integrates radially into an
    # equi-1/5-Hölder bound for F_R(s)=R^-1 int_{B_R}|W(s)|^2.
    phase_holder = F(1, 5)
    core_lipschitz_holder = F(1)
    assert phase_holder < core_lipschitz_holder

    # On the correction annulus: grad(chi_R)=O(R^-1),
    # W=O(R^-1), so div(chi_R W)=O(R^-2).
    cutoff_gradient_power = F(-1)
    velocity_power = F(-1)
    divergence_power = cutoff_gradient_power + velocity_power
    divergence_l2_power = divergence_power + F(3, 2)
    assert divergence_power == F(-2)
    assert divergence_l2_power == F(-1, 2)

    # Scale-invariant Bogovskii gradient bound and annular Poincare:
    bogovskii_gradient_power = divergence_l2_power
    bogovskii_l2_power = F(1) + bogovskii_gradient_power
    assert bogovskii_gradient_power == F(-1, 2)
    assert bogovskii_l2_power == F(1, 2)

    # For W=R^-1 Z and dy=R^3 d(log R) dtheta:
    # L2 mass per fixed log-annulus scales like R, while L3 mass is O(1).
    annular_l2_power = F(3) - 2
    annular_l3_power = F(3) - 3
    assert annular_l2_power == F(1)
    assert annular_l3_power == 0

    # Profile cutoff and correction both have squared L2 size O(R).
    profile_mass_power = F(1)
    correction_mass_power = 2 * bogovskii_l2_power
    assert correction_mass_power == F(1)
    assert profile_mass_power == correction_mass_power

    # Tail H1 error: int_R^inf r^2 * r^-4 dr = O(R^-1),
    # so the L2 norm of the gradient error is O(R^-1/2).
    gradient_tail_squared_power = F(-1)
    gradient_tail_power = gradient_tail_squared_power / 2
    assert gradient_tail_power == F(-1, 2)

    # Physical rescaling tau=delta^2/R^2 turns profile mass O(R)
    # into a nonzero bounded kinetic energy O(delta).
    tau_sqrt_power_in_R = F(-1)
    physical_energy_power_in_R = tau_sqrt_power_in_R + profile_mass_power
    assert physical_energy_power_in_R == 0

    # The physical homogeneous-H1 cutoff error is
    # tau^-1/4 * R^-1/2 = delta^-1/2, independent of R.
    tau_minus_quarter_power_in_R = F(1, 2)
    physical_h1_error_power_in_R = tau_minus_quarter_power_in_R + gradient_tail_power
    assert physical_h1_error_power_in_R == 0

    # Navier-Stokes scaling preserves the critical L3 norm:
    # tau^-1/2 * tau^(3/6) = 1.
    physical_l3_power = F(-3, 2) + F(3, 2)
    assert physical_l3_power == 0

    # Exact constants for a synthetic high-value tangent set:
    # c_align = eta^2 * mu * kappa / 8 and each annulus contributes
    # c3 = eta^3 * mu / 16 to the L3 cubed integral.
    eta, mu, kappa = F(1, 2), F(1, 3), F(1, 2)
    c_align = eta * eta * mu * kappa / 8
    c3_per_annulus = eta * eta * eta * mu / 16
    assert c_align == F(1, 192)
    assert c3_per_annulus == F(1, 384)
    assert 7 * c3_per_annulus == F(7, 384)

    print("PASS: phase equicontinuity, Bogovskii scaling, H1 tail error,")
    print("      fixed-support energy, and critical-L3 annulus scaling.")


if __name__ == "__main__":
    main()

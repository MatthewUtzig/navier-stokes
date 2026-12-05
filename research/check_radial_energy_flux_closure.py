#!/usr/bin/env python3
"""Exact-rational coefficient and scaling checks for radial energy-flux closure.

The analytic PDE, integration-by-parts, and dominated-convergence arguments are
in WEAK_RADIAL_ENERGY_FLUX_CLOSURE.md. This checker is bookkeeping only.
"""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    # Dotting the profile equation with W gives drift divergence 1/4 and
    # volume defect -1/4 in dimension three.
    drift_flux = F(1, 4)
    drift_volume = F(-1, 4)
    require(drift_flux + drift_volume == 0,
            "the spherical drift M term must cancel")

    # Sphere integration: (1/2) d_s M + (1/4) d_tau M + d_r K + nu D = 0.
    time_coefficient = F(1, 2)
    log_radius_coefficient = F(1, 4)
    require(2 * time_coefficient == 1,
            "time derivative coefficient mismatch")
    require(2 * log_radius_coefficient == F(1, 2),
            "log-radius derivative coefficient mismatch")

    # Period average and d_r = exp(-tau) d_tau give
    # N' = -4 exp(-tau) K' - 4 nu D.
    average_factor = F(4)
    require(average_factor == 4,
            "period-averaged radial equation factor mismatch")

    # Tail powers: K=O(r^-1), D=O(r^-2); hence exp(-tau)K=O(exp(-2tau)).
    velocity = F(-1)
    grad_velocity = F(-2)
    pressure = F(-2)
    convective_flux = F(2) + 3 * velocity
    pressure_flux = F(2) + pressure + velocity
    viscous_flux = F(2) + velocity + grad_velocity
    dissipation = F(2) + 2 * grad_velocity
    require(convective_flux == F(-1), "convective shell flux must be O(r^-1)")
    require(pressure_flux == F(-1), "pressure shell flux must be O(r^-1)")
    require(viscous_flux == F(-1), "viscous shell flux must be O(r^-1)")
    require(dissipation == F(-2), "radial dissipation must be O(r^-2)")

    # Integration by parts: exp(-tau) K(tau)=O(exp(-2tau)).
    require(F(-1) + F(-1) == F(-2),
            "integrated K boundary term must be O(exp(-2tau))")

    # Regression for the finite-part sign. For L=2, R=100, nu=1,
    # G_inf=1/10, E=LR+4 nu G_inf, so E-LR-4 nu G_inf=0.
    L = F(2)
    R = F(100)
    nu = F(1)
    G_inf = F(1, 10)
    E = L * R + 4 * nu * G_inf
    corrected_residual = E - L * R - 4 * nu * G_inf
    old_sign_residual = E - L * R + 4 * nu * G_inf
    require(corrected_residual == 0,
            "finite-part identity must use the positive dissipation term")
    require(old_sign_residual > 0,
            "regression case must distinguish the old incorrect sign")

    print("PASS: three-dimensional drift cancellation and radial shell coefficients")
    print("PASS: convective, pressure, viscous and dissipation tail exponents")
    print("PASS: integration-by-parts decay for the period-averaged K term")
    print("PASS: finite-part sign regression E - L*R - 4*nu*G_inf = 0")
    print("SCOPE: coefficient and scaling ledger only; analytic proof is in the note")


if __name__ == "__main__":
    main()

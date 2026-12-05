#!/usr/bin/env python3
"""Exact-rational scaling and shell-exponent audit for weak DSS trace closure.

This checks exponent arithmetic only. It does not verify the PDE, pressure
reconstruction, local energy equality, ESS criterion, or profile existence.
"""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def physical_scaling(dimension: int, p: F) -> F:
    """Exponent beta in integral |u|^p dx = tau^beta integral |W|^p dy."""
    return (F(dimension) - p) / 2


def main() -> None:
    d = 3

    # u=tau^(-1/2) W(x/sqrt(tau)): the critical L3 integral is invariant.
    require(physical_scaling(d, F(2)) == F(1, 2), "L2 scaling exponent")
    require(physical_scaling(d, F(3)) == 0, "critical L3 scaling exponent")
    require(physical_scaling(d, F(6)) == F(-3, 2), "L6 scaling exponent")
    grad_l2 = F(d - 4, 2)
    require(grad_l2 == F(-1, 2), "gradient L2 scaling exponent")
    drift_energy_residual = F(1, 2) - F(d, 4)
    require(drift_energy_residual == F(-1, 4),
            "three-dimensional similarity energy drift coefficient")

    # On a fixed physical ball, L6/L3 pressure slice bounds give these
    # local space-time density powers. All must be integrable at tau=0.
    local_u2 = F(-1, 2)
    local_u3 = F(-d, 4)
    local_p32 = F(-d, 4)
    local_pu = F(-d, 4)
    local_grad2 = grad_l2
    for name, exponent in (
        ("u squared", local_u2),
        ("u cubed", local_u3),
        ("pressure 3/2", local_p32),
        ("pressure-velocity flux", local_pu),
        ("gradient squared", local_grad2),
    ):
        require(exponent > -1, f"{name} is not time-integrable")
    require(local_u3 == F(-3, 4), "local cubic exponent")
    require(local_p32 == F(-3, 4), "local pressure exponent")
    require(local_pu == F(-3, 4), "local pressure-flux exponent")

    # Positive-trace Lq concentration specialized to the weak-profile q=6
    # bound: phase measure loses R^(3/2), and the physical time-map
    # Jacobian loses another R^2, giving R^(7/2).
    q_profile = F(6)
    phase_measure_decay = F(d) * (1 - F(d) / q_profile)
    physical_time_jacobian_decay = F(2)
    physical_time_measure_decay = phase_measure_decay + physical_time_jacobian_decay
    require(phase_measure_decay == F(3, 2), "q=6 phase concentration exponent")
    require(physical_time_measure_decay == F(7, 2),
            "q=6 physical time concentration exponent")

    # Zero-trace branch: shell L2 mass is O(S^(1/2)). Interpolate with
    # uniform L6, use q in L3, and pair W with grad W in L2.
    shell_l2_mass = F(1, 2)
    shell_w3 = F(3, 4) * shell_l2_mass
    shell_qw = F(d, 6) + shell_l2_mass / 2
    shell_wgrad = shell_l2_mass / 2
    require(shell_w3 == F(3, 8), "W^3 shell exponent")
    require(shell_qw == F(3, 4), "qW shell exponent")
    require(shell_wgrad == F(1, 4), "W grad W shell exponent")

    # Coarea contributes S^(-2); all three dyadic tails are summable,
    # and the slowest O(R^(-5/4)) is o(R^(-1)).
    tail_w3 = F(2) - shell_w3
    tail_qw = F(2) - shell_qw
    tail_wgrad = F(2) - shell_wgrad
    require((tail_w3, tail_qw, tail_wgrad) ==
            (F(13, 8), F(5, 4), F(7, 4)), "weighted tail exponents")
    slowest_tail = min(tail_w3, tail_qw, tail_wgrad)
    require(slowest_tail == F(5, 4) and slowest_tail > 1,
            "zero-trace flux tail must be o(R^-1)")
    require(slowest_tail - 1 == F(1, 4),
            "G(R) residual must decay at least as R^-1/4")

    # General trace law: |y|^-2 is L2 on the exterior with norm R^-1/2,
    # and L3 with norm R^-1. These are the pressure/convection and
    # diffusion estimates, respectively.
    radial_l2_tail = F(d, 2) - F(2)
    radial_l3_tail = F(d, 3) - F(2)
    require(radial_l2_tail == F(-1, 2), "|y|^-2 exterior L2 scaling")
    require(radial_l3_tail == F(-1), "|y|^-2 exterior L3 scaling")

    # Positive trace: G(2R)-G(R) >= ell*R/2 eventually. Since 1/r >=
    # 1/(2R) on [R,2R], the log-annulus Z=rW L2 mass is >= ell/4.
    annulus_trace_factor = F(1, 2) * F(1, 2)
    require(annulus_trace_factor == F(1, 4),
            "positive trace annulus lower-bound constant")
    # If integral h_R >= c log R, threshold c log R/(2P) leaves at most
    # half the mass on the complement; hence the superlevel set has
    # positive phase measure without any continuity assumption.
    complement_mass_fraction = F(1, 2)
    require(complement_mass_fraction < 1,
            "phase superlevel set must have positive measure")

    print("PASS: weak-DSS trace exponents, physical scaling, and phase-set arithmetic")


if __name__ == "__main__":
    main()

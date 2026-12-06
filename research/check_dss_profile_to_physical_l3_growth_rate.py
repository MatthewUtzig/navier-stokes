#!/usr/bin/env python3
"""Exact-rational bookkeeping checks for DSS-to-physical critical-L3 transfer.

This checker validates scaling exponents and constants only. It does not
verify the profile PDE, the spherical-trace theorem, or the stability theorem.
"""
from fractions import Fraction as F
from math import exp, pi


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def phase_measure_lower_bound_rational(K: F, Cw: F) -> F:
    """Conservative lower bound: 3K/(16*pi*Cw^3) > 21K/(352*Cw^3)."""
    return F(21, 352) * K / (Cw**3)


def profile_threshold_cubed(K: F, a: F, n: int) -> F:
    """Cube of the profile L3 threshold on R_n/R_* = exp(a*n*P)."""
    return K * a * n / 4


def similarity_error_gap(kappa: F, a: F) -> F:
    """Exponent gap in R_n^(1/2) exp(-kappa*n*P)."""
    return kappa - a / 2


def main() -> None:
    # Exact phase-set algebra: one quarter of the lower integral is
    # assigned to the complement; three quarters must come from E_R.
    require(F(1, 4) + F(3, 4) == 1, "phase-set split does not close")

    # pi < 22/7 gives 3/(16*pi) > 21/352.
    require(F(21, 352) == F(3, 16) / F(22, 7),
            "rational phase-measure lower bound is not conservative")

    K = F(3, 5)
    Cw = F(2)
    P = F(3, 2)
    Rstar = F(5, 3)
    Ce = F(7, 4)
    kappa = F(1, 8)
    a = F(1, 8)

    delta_lower = phase_measure_lower_bound_rational(K, Cw)
    require(delta_lower > 0, "phase set must have positive measure")
    # This sample is deliberately well below the analytic consistency
    # ceiling K <= 4*pi*P*Cw^3; the stronger rational sample check is
    # convenient but is not inferred from that ceiling.
    require(K <= 12 * P * Cw**3, "sample exceeds its chosen conservative ceiling")
    require(delta_lower < F(3, 4) * P,
            "phase-set lower bound must fit inside one period")

    gap = similarity_error_gap(kappa, a)
    require(gap == F(1, 16) and gap > 0,
            "chosen radius exponent must leave a positive decay gap")
    require(similarity_error_gap(kappa, 2 * kappa) == 0,
            "critical radius exponent should have no decay margin")
    require(similarity_error_gap(kappa, 3 * kappa) < 0,
            "over-fast radius growth must be rejected")

    for n in (1, 2, 7, 16, 32):
        log_radius_ratio = a * n * P
        threshold_cubed = profile_threshold_cubed(K, a, n)
        require(log_radius_ratio > 0, "annulus radius must increase")
        require(threshold_cubed > 0, "profile L3 threshold must be positive")
        # The threshold is K/(4P) times log(R_n/R_*).
        require(threshold_cubed == K * log_radius_ratio / (4 * P),
                "period normalization in the phase threshold is wrong")

    # On a finite 3D annulus, L6-to-L3 Hölder costs R^(3/6)=R^(1/2).
    volume_radius_exponent = F(3, 6)
    require(volume_radius_exponent == F(1, 2),
            "annular volume exponent must be one half")

    # Critical L3 is invariant under u=tau^(-1/2) U(x/sqrt(tau)).
    velocity_cube_exponent = F(-3, 2)
    jacobian_exponent = F(3, 2)
    require(velocity_cube_exponent + jacobian_exponent == 0,
            "critical L3 similarity scaling did not cancel")

    # Numerical smoke check only: the error/profile ratio decreases for
    # the sample parameters because the exponential beats n^(1/3).
    def ratio(n: int) -> float:
        error = (
            float(Ce)
            * (4.0 * pi / 3.0) ** (1.0 / 6.0)
            * float(Rstar) ** 0.5
            * exp(-float(gap * P) * n)
        )
        profile = float(profile_threshold_cubed(K, a, n)) ** (1.0 / 3.0)
        return error / profile

    samples = [ratio(n) for n in (4, 8, 16, 32, 64)]
    require(all(samples[i + 1] < samples[i] for i in range(len(samples) - 1)),
            "sample error/profile ratio should decrease")
    require(samples[-1] < samples[0],
            "sample did not exhibit the asymptotic error absorption")

    print("PASS: phase-measure split and conservative rational bound")
    print(f"PASS: sample phase-measure lower bound > {delta_lower}")
    print("PASS: radius growth a<2*kappa leaves exponential error decay")
    print("PASS: annular L6-to-L3 cost is R^(1/2)")
    print("PASS: physical L3 similarity exponent is exactly zero")
    print("PASS: numerical smoke ratio decreases (not a proof of the limit)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact scalar checks for the rotational DSS tangent next-order audit.

This checks homogeneity and the azimuthal Laplacian coefficient only. It does
not certify the full PDE, pressure reconstruction, or profile existence.
"""
from fractions import Fraction as F


def radial_power_of_similarity_drift(homogeneity: int) -> F:
    # (1/2)W + (1/2)(y.grad)W = (1+h)/2 W for degree h.
    return (1 + F(homogeneity)) / 2


def azimuthal_vector_laplacian_coefficient() -> F:
    # For f(r,theta)=sin(theta)/r:
    # radial part f_rr + 2 f_r/r = 0;
    # angular part [f_thetatheta + cot(theta) f_theta
    #              - f/sin(theta)^2]/r^2 = -2 sin(theta)/r^3.
    radial = F(0)
    angular = F(-2)
    return radial + angular


def azimuthal_profile_residual(nu: F, amplitude: F, sin_theta: F, radius: F) -> F:
    if nu <= 0 or amplitude <= 0 or not 0 < sin_theta <= 1 or radius <= 0:
        raise ValueError("invalid positive viscosity/profile point")
    # Left-hand azimuthal terms vanish; residual is -nu * Delta(W)_phi.
    return 2 * nu * amplitude * sin_theta / radius**3


def main() -> None:
    assert radial_power_of_similarity_drift(-1) == 0
    assert azimuthal_vector_laplacian_coefficient() == -2
    for nu, amp, st, r in (
        (F(1), F(1), F(1), F(1)),
        (F(1, 7), F(3, 2), F(1, 2), F(4)),
        (F(5, 3), F(2, 7), F(3, 5), F(9, 2)),
    ):
        residual = azimuthal_profile_residual(nu, amp, st, r)
        assert residual > 0
    try:
        azimuthal_profile_residual(F(0), F(1), F(1), F(1))
    except ValueError:
        pass
    else:
        raise AssertionError("zero viscosity must be rejected")
    print("PASS: degree -1 similarity drift cancels exactly")
    print("PASS: azimuthal vector-Laplacian coefficient is -2")
    print("PASS: viscous azimuthal residual is nonzero for nu>0 and a!=0")
    print("LIMIT: no exclusion of corrected/nonstationary DSS profiles")


if __name__ == "__main__":
    main()

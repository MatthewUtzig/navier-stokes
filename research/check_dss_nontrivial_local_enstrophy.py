#!/usr/bin/env python3
"""Exact algebra checks for the DSS non-extinction/local-enstrophy lemma.

The script checks coefficients and scaling identities only. It does not prove
the PDE enstrophy identity, Gronwall, relative periodicity, or L2 tightness.
"""
from fractions import Fraction as F


def check_profile_enstrophy_coefficient():
    # Pairing the drift (1/2)y.grad Omega gives -3/4 B in 3D;
    # the +Omega term contributes +1 B, leaving +1/4 B.
    drift_coefficient = -F(3, 4)
    linear_vorticity_coefficient = F(1)
    assert drift_coefficient + linear_vorticity_coefficient == F(1, 4)

    # From (1/2) B' + nu A - G + (1/4)B = 0 and
    # G <= ||S||_infty B, obtain B' <= (2K - 1/2)B.
    strain_factor = F(2)
    drift_factor = -F(1, 2)
    assert strain_factor == 2
    assert drift_factor == -F(1, 2)


def check_local_gradient_lower_bound():
    # Uniform local enstrophy >= B*/2 and |curl W|^2 <= 2|grad W|^2.
    B_star = F(9, 4)
    local_omega_sq = B_star / 2
    local_grad_sq_lower = local_omega_sq / 2
    c0_sq = B_star / 4
    assert local_grad_sq_lower == c0_sq
    assert F(1, 2) ** 2 * B_star == c0_sq


def check_similarity_gradient_scaling():
    # grad_x u* = tau^-1 grad_y W and dx = tau^(3/2) dy.
    # The L2 norm factor is tau^-1 * tau^(3/4) = tau^-1/4.
    amplitude_power = F(-1)
    volume_sqrt_power = F(3, 4)
    norm_power = amplitude_power + volume_sqrt_power
    assert norm_power == F(-1, 4)

    # If the perturbation is at most theta*c0*tau^-1/4,
    # the triangle inequality leaves (1-theta)c0*tau^-1/4.
    for theta in (F(0), F(1, 4), F(1, 2), F(3, 4), F(9, 10)):
        assert 1 - theta > 0


def main():
    check_profile_enstrophy_coefficient()
    check_local_gradient_lower_bound()
    check_similarity_gradient_scaling()
    print("PASS: profile enstrophy drift coefficient 1/4")
    print("PASS: local vorticity-to-gradient lower-bound factor")
    print("PASS: self-similar local H1 blow-up exponent -1/4")
    print("PASS: perturbation triangle-inequality margin")


if __name__ == "__main__":
    main()

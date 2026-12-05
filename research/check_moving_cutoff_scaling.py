#!/usr/bin/env python3
"""Exact-rational scaling checks for the moving-cutoff localization lemma.

These checks verify algebraic exponents only; the functional and PDE estimates
are proved, with their hypotheses, in MOVING_CUTOFF_DILATION_CANCELLATION.md.
"""
from fractions import Fraction as Q


def transport_commutator_coefficient(alpha: Q) -> Q:
    return Q(1, 2) - alpha


def physical_radius_power(alpha: Q) -> Q:
    # sqrt(tau) ~ exp(-s/2), while R(s) ~ exp(alpha*s).
    return alpha - Q(1, 2)


def correction_time_residual_power(sigma: Q) -> Q:
    # L_sim B_R = R^-1 partial_s b_R; the annular L2 volume contributes R^(3/2).
    return Q(1, 2) - sigma


def main() -> None:
    # General moving-cutoff commutator and the fixed-physical-radius choice.
    assert transport_commutator_coefficient(Q(0)) == Q(1, 2)
    assert transport_commutator_coefficient(Q(1, 4)) == Q(1, 4)
    assert transport_commutator_coefficient(Q(1, 2)) == 0
    assert transport_commutator_coefficient(Q(3, 4)) == Q(-1, 4)
    assert physical_radius_power(Q(1, 2)) == 0

    # Scale of B_R=R^-1 b(y/R), its gradient, and its Laplacian in 3D.
    assert Q(-1) + Q(3, 2) == Q(1, 2)
    assert Q(-2) + Q(3, 2) == Q(-1, 2)
    assert Q(-3) + Q(3, 2) == Q(-3, 2)

    # The correction-time residual vanishes precisely under sigma > 1/2.
    assert correction_time_residual_power(Q(3, 4)) == Q(-1, 4)
    assert correction_time_residual_power(Q(1, 2)) == 0
    assert correction_time_residual_power(Q(1, 4)) == Q(1, 4)

    print("PASS: moving-cutoff commutator and fixed physical radius")
    print("PASS: annular corrector, gradient, and Laplacian scaling")
    print("PASS: correction-time residual threshold sigma > 1/2")


if __name__ == "__main__":
    main()

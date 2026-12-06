#!/usr/bin/env python3
"""Exact-rational checks for the axisymmetric swirl-quotient identities.

This is an algebraic regression for the conditional PDE lemma in
AXISYMMETRIC_SWIRL_STRAIN_GRONWALL_CRITERION_20261206.md. It is not a
Navier--Stokes simulation or a proof of global regularity/blow-up.
"""
from fractions import Fraction as Q


def check_lift_identity(a: Q, radial_derivative_a: Q, uz_z: Q) -> None:
    # Cylindrical incompressibility for u^r = r*a:
    # (1/r) d_r(r*u^r) + d_z u^z = 2*a + r*d_r(a) + d_z(u^z) = 0.
    assert 2 * a + radial_derivative_a + uz_z == 0

    # For V=(a*x',u^z) on R^4 x R:
    # div_5 V = 4*a + r*d_r(a) + d_z(u^z) = 2*a.
    div5_v = 4 * a + radial_derivative_a + uz_z
    assert div5_v == 2 * a

    # Therefore div(V*xi) = V.grad(xi) + 2*a*xi; the reaction
    # coefficient in the non-divergence equation is exactly div_5 V.
    assert div5_v - 2 * a == 0


def check_energy_sign(a: Q, xi_squared: Q) -> None:
    # Integration by parts: int xi V.grad(xi) = -1/2 int div(V) xi^2.
    # Since div(V)=2a, the right-hand side is -int a xi^2.
    transport_energy = -(Q(1, 2) * (2 * a) * xi_squared)
    production = -a * xi_squared
    assert transport_energy == production


def check_gronwall_factor(slabs: list[tuple[Q, Q]]) -> None:
    # D+ ||xi||_infty <= 2 ||a^-||_infty ||xi||_infty.
    # Piecewise-constant slab bounds compose multiplicatively, hence
    # the total exponential exponent is 2 * sum(dt * bound).
    assert all(dt >= 0 and bound >= 0 for dt, bound in slabs)
    exponent = 2 * sum((dt * bound for dt, bound in slabs), Q(0))
    assert exponent == Q(101, 210)

    # Each slab's factor is >= 1 and increasing in its strain bound.
    for dt, bound in slabs:
        assert 2 * dt * bound >= 0
        assert 2 * dt * (bound + Q(1, 100)) >= 2 * dt * bound


def main() -> None:
    samples = [
        (Q(1, 3), Q(-2, 7), Q(-8, 21)),
        (Q(-2, 5), Q(3, 11), Q(29, 55)),
        (Q(0), Q(0), Q(0)),
    ]
    for sample in samples:
        check_lift_identity(*sample)

    for a in (Q(-3, 7), Q(0), Q(5, 9)):
        check_energy_sign(a, Q(7, 13))

    slabs = [
        (Q(1, 3), Q(2, 5)),
        (Q(1, 7), Q(3, 4)),
        (Q(0), Q(9, 10)),
    ]
    check_gronwall_factor(slabs)
    print("PASS: 5D divergence lift, energy-production sign, and exact Gronwall exponent")


if __name__ == "__main__":
    main()

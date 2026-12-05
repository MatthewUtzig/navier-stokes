#!/usr/bin/env python3
"""Exact-rational regression for the radial local-energy flux coefficients.

This checks dimensional coefficients, decay exponents, cutoff cancellation,
and finite-energy/phase-averaging scaling exponents only. It does not verify
the Navier--Stokes profile or replace the analytic proof in the note.
"""
from fractions import Fraction as Q


def drift_residual_after_divergence(dimension):
    # (1/2)|W|^2 - (1/4) div(y |W|^2) leaves (2-d)/4 |W|^2.
    return Q(2 - dimension, 4)


def radial_shell_residual(dimension):
    # Multiplying the local-energy identity by 2 r^(d-1) doubles its
    # residual coefficient; the radial drift derivative contributes +1/2.
    return 2 * drift_residual_after_divergence(dimension) + Q(1, 2)


def main():
    expected = {
        2: Q(1, 2),
        3: Q(0),
        4: Q(-1, 2),
        5: Q(-1),
    }
    for dimension, value in expected.items():
        actual = radial_shell_residual(dimension)
        assert actual == value, (dimension, actual, value)
    assert radial_shell_residual(3) == 0

    # With W~r^-1, grad W~r^-2, q~r^-2, all radial fluxes are O(r^-1).
    flux_exponents = {
        "convective": 2 + 3 * (-1),
        "pressure": 2 + (-2) + (-1),
        "viscous": 2 + (-1) + (-2),
    }
    assert set(flux_exponents.values()) == {-1}
    assert 2 + 2 * (-2) == -2  # shell dissipation

    # L4 interpolation: 1/4 = (1/4)(1/2) + (3/4)(1/6).
    assert Q(1, 4) == Q(1, 4) * Q(1, 2) + Q(3, 4) * Q(1, 6)
    # For q(s,y)=tau*p(t,sqrt(tau)*y), ||q||_2^2 scales as tau^(2-3/2).
    assert Q(2) - Q(3, 2) == Q(1, 2)

    # Phase-averaged tail remainder: sqrt(tau) * (sqrt(tau)/rho)=tau/rho.
    assert Q(1, 2) + Q(1, 2) == Q(1)

    # M_inf>0 gives angular L3 lower tail r^2*(r^-2)^(3/2)=r^-1.
    assert Q(2) + Q(3, 2) * Q(-2) == Q(-1)
    # Critical L3 norm is scale invariant: tau^(-3/2)*tau^(3/2)=1.
    assert Q(-3, 2) + Q(3, 2) == Q(0)

    # The cutoff identity is integral Phi = [rho chi(rho)^2]_0^infinity = 0.
    chi_at_zero = Q(1)
    endpoint_zero = Q(0) * chi_at_zero**2
    endpoint_infinity = Q(2) * Q(0)
    assert endpoint_zero == endpoint_infinity == 0

    # N(log r)-M_inf is integrable: O(1) near 0 and O(r^-2) at infinity.
    near_zero_exponent = 0
    far_field_exponent = -2
    assert near_zero_exponent > -1
    assert far_field_exponent < -1

    print("PASS: exact 3D drift cancellation in the radial shell equation")
    print(f"PASS: radial flux exponents {flux_exponents}; dissipation exponent -2")
    print("PASS: L4 interpolation, pressure scaling, and phase-energy remainder")
    print("PASS: critical L3 scaling and logarithmic tail exponent")
    print("PASS: cutoff boundary term and radial integrability exponents")
    print("SCOPE: algebraic regression only; no profile or blow-up claim")


if __name__ == "__main__":
    main()

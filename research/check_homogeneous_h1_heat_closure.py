#!/usr/bin/env python3
"""Exact-rational exponent checks for the homogeneous-H1 heat/DSS closure.

This is an algebraic regression only. It does not prove the PDE estimates,
maximal regularity, existence of a DSS profile, or the blow-up claim.
"""
from fractions import Fraction as Q


def main() -> None:
    # L2 -> dot-H1 heat smoothing has kernel tau^(-1/2).
    alpha = Q(1, 2)
    q = Q(4, 3)  # conjugate exponent to the forcing time exponent 4
    singular_power = alpha * q
    assert singular_power == Q(2, 3)
    assert Q(1) - singular_power == Q(1, 3)  # integral of tau^(-2/3)
    assert Q(1, 3) * Q(3, 4) == Q(1, 4)  # Duhamel C_t dot-H1 factor
    assert Q(3, 4) == 1 / q

    # Similarity normalization: lambda=exp(tau/2), dt=exp(-tau) d tau.
    # A quadratic velocity term has physical L2 scale exp(3 tau/4).
    quadratic_l2_exponent = Q(3, 4)
    l4_time_weight = 4 * quadratic_l2_exponent - 1
    assert l4_time_weight == Q(2)
    assert l4_time_weight / 4 == Q(1, 2)  # exp(P/2), not exp(P)

    # The physical time derivative has the same spatial L2 scale.
    transport_l2_exponent = Q(3, 4)
    z3_weight = 3 * transport_l2_exponent - 1
    assert z3_weight == Q(5, 4)  # (1-t)^(5/4)
    assert (Q(1) - Q(3, 4)) / 3 == Q(1, 12)  # Holder factor L^(1/12)

    # Profile nonlinearity: M6 * X_*^(1/2) * Y^(1/2).
    # Raising to the fourth power and integrating Y^2 gives D2^2.
    assert 4 * Q(1) == Q(4)  # M6^4
    assert 4 * Q(1, 2) == Q(2)  # X_*^2
    assert 4 * Q(1, 2) == Q(2)  # Y^2 before time integration
    assert Q(2) / 4 == Q(1, 2)  # D2 exponent after the fourth root

    # Young absorption:
    # nu*Y <= T + a*sqrt(Y), a = C_S^(3/2) X^(3/2).
    # a*sqrt(Y) <= nu*Y/2 + a^2/(2*nu), hence
    # Y <= 2*T/nu + C_S^3*X^3/nu^2.
    assert 2 * Q(1, 2) == Q(1)
    assert 2 * Q(3, 2) == Q(3)

    # ||X^3||_{L3(0,P)} <= P^(1/3) X_*^3.
    assert Q(9) / 3 == Q(3)
    assert Q(1, 3) * 3 == Q(1)

    print("homogeneous-H1 heat/DSS exponent checks: PASS")


if __name__ == "__main__":
    main()

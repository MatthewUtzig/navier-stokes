#!/usr/bin/env python3
"""Exact algebra/scaling checks for DILATION_DEFECT_TEMPORAL_MOMENT_CLOSURE.md.

This checks exponent bookkeeping and the Young-square identity only.
It is not a Navier-Stokes solver or a proof of the profile hypotheses.
"""
from fractions import Fraction


def check_interpolation_exponents() -> None:
    # L^3 interpolation between L^2 and L^6:
    # 1/3 = (1/2)(1/2) + (1/2)(1/6).
    assert Fraction(1, 3) == (
        Fraction(1, 2) * Fraction(1, 2)
        + Fraction(1, 2) * Fraction(1, 6)
    )
    # The nonlinear product has X^(3/2) Y^(1/2); Young squares
    # the coefficient and therefore produces X^3.
    assert 2 * Fraction(3, 2) == 3
    assert 2 * Fraction(1, 2) == 1
    # The L^3 norm of a time-uniform X^3 bound contributes P^(1/3).
    assert Fraction(3, 3) == 1


def check_annular_scaling() -> None:
    # In d=3, phi_R(y)=R^-1 phi(y/R).
    # A k-th spatial derivative has amplitude R^(-1-k);
    # its L^p norm has exponent -1-k+d/p.
    d = Fraction(3, 1)
    l6_field = Fraction(-1, 1) + d / 6
    l2_gradient = Fraction(-2, 1) + d / 2
    l2_hessian = Fraction(-3, 1) + d / 2
    l2_dilation_defect = Fraction(-1, 1) + d / 2
    l2_laplacian = Fraction(-3, 1) + d / 2
    l2_quadratic = Fraction(-3, 1) + d / 2
    assert l6_field == Fraction(-1, 2)
    assert l2_gradient == Fraction(-1, 2)
    assert l2_hessian == Fraction(-3, 2)
    assert l2_dilation_defect == Fraction(1, 2)
    assert l2_laplacian == Fraction(-3, 2)
    assert l2_quadratic == Fraction(-3, 2)


def check_young_identity() -> None:
    # nu*Y/2 + a^2/(2*nu) - a*sqrt(Y)
    # = (nu*sqrt(Y) - a)^2/(2*nu) >= 0.
    rationals = (
        Fraction(1, 5),
        Fraction(1, 2),
        Fraction(1),
        Fraction(3, 2),
        Fraction(5),
    )
    for nu in rationals:
        for z in rationals:  # z = sqrt(Y) >= 0
            for a in rationals:
                lhs = nu * z * z / 2 + a * a / (2 * nu) - a * z
                rhs = (nu * z - a) ** 2 / (2 * nu)
                assert lhs == rhs
                assert lhs >= 0


def main() -> None:
    check_interpolation_exponents()
    check_annular_scaling()
    check_young_identity()
    print("PASS: interpolation, annular scaling, and exact Young-square checks")
    print("NOTE: analytic PDE, Sobolev, tail, and certificate hypotheses remain external")


if __name__ == "__main__":
    main()

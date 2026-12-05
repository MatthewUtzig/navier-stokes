#!/usr/bin/env python3
"""Exact-rational checks for the residual-aware Betchov/Talenti peak floor.

The profile PDE identity, Betchov relation, Talenti inequality, and
uniform residual-pairing hypothesis are analytical inputs. This script
checks only the scalar minimization and exact constant conversion.
"""
from fractions import Fraction as F


def scalar_minimum_fourth(nu: F, a: F) -> F:
    """min_{z>0} ((nu*z+a)/z^(3/4))^4."""
    if nu <= 0 or a <= 0:
        raise ValueError("nu and residual margin a must be positive")
    return F(256, 27) * nu**3 * a


def peak_floor_fourth_over_pi_fourth(nu: F, theta: F) -> F:
    """K in X_peak^4 >= K*pi^4, for theta in [0,1/4)."""
    if nu <= 0:
        raise ValueError("viscosity must be positive")
    if theta < 0 or theta >= F(1, 4):
        raise ValueError("residual ratio must lie in [0, 1/4)")
    a = F(1, 4) - theta
    return F(11664) * nu**3 * a


def main() -> None:
    nus = (F(1, 10), F(1, 4), F(2, 3), F(1), F(7, 3), F(10))
    thetas = (F(0), F(1, 32), F(1, 16), F(1, 8), F(3, 16), F(1, 4) - F(1, 100))
    z_grid = (F(1, 100), F(1, 20), F(1, 4), F(1, 2), F(1), F(3, 2), F(3), F(10), F(100))

    for nu in nus:
        for theta in thetas:
            a = F(1, 4) - theta
            z_star = F(3) * a / nu
            min_value = scalar_minimum_fourth(nu, a)
            at_star = (nu * z_star + a) ** 4 / z_star**3
            assert at_star == min_value

            for z in z_grid:
                value = (nu * z + a) ** 4 / z**3
                assert value >= min_value

            # C0 = 2/(3^(9/4)*pi), so C0^(-4)/pi^4 = 3^9/16.
            peak_coefficient = F(3**9, 16) * min_value
            assert peak_coefficient == peak_floor_fourth_over_pi_fourth(nu, theta)

    # Exact-profile limit: theta=0 gives X_*^4 >= 2916*pi^4*nu^3.
    for nu in nus:
        assert peak_floor_fourth_over_pi_fourth(nu, F(0)) == F(2916) * nu**3

    # The margin vanishes continuously as theta approaches 1/4.
    near_boundary = F(1, 4) - F(1, 1000)
    assert peak_floor_fourth_over_pi_fourth(F(1), near_boundary) == F(11664, 1000)

    for invalid in (F(1, 4), F(1, 3), F(-1, 10)):
        try:
            peak_floor_fourth_over_pi_fourth(F(1), invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid residual ratio accepted")

    print("PASS: residual-margin weighted AM-GM minimizer")
    print("PASS: exact coefficient 11664*pi^4*nu^3*(1/4-theta)")
    print("PASS: exact-profile limit recovers 3*sqrt(6)*pi*nu^(3/4)")
    print("PASS: threshold degenerates at the 1/4 residual margin")
    print("SCOPE: algebraic regression only; no PDE or certificate verification")


if __name__ == "__main__":
    main()

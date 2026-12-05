#!/usr/bin/env python3
"""Exact-rational check of the one-variable minimization in the enstrophy bound."""
from fractions import Fraction as F
import json


def objective_fourth_power(nu: F, x: F) -> F:
    if nu <= 0:
        raise ValueError("viscosity must be positive")
    if x <= 0:
        raise ValueError("dissipation/enstrophy ratio must be positive")
    return (F(1, 4) + nu * x) ** 4 / x ** 3


def derivative_sign_factor(nu: F, x: F) -> F:
    if nu <= 0 or x <= 0:
        raise ValueError("nu and x must be positive")
    return nu * x - F(3, 4)


def minimizer(nu: F) -> F:
    if nu <= 0:
        raise ValueError("viscosity must be positive")
    return F(3, 4) / nu


def minimum_value(nu: F) -> F:
    if nu <= 0:
        raise ValueError("viscosity must be positive")
    return F(64, 27) * nu ** 3


def verify(nu: F) -> dict:
    x_star = minimizer(nu)
    h_star = minimum_value(nu)
    if objective_fourth_power(nu, x_star) != h_star:
        raise AssertionError("objective does not attain the claimed exact minimum")
    if derivative_sign_factor(nu, x_star / 2) >= 0:
        raise AssertionError("derivative must be negative left of the minimizer")
    if derivative_sign_factor(nu, x_star) != 0:
        raise AssertionError("derivative must vanish at the minimizer")
    if derivative_sign_factor(nu, 2 * x_star) <= 0:
        raise AssertionError("derivative must be positive right of the minimizer")
    samples = (x_star / 4, x_star / 2, x_star, 2 * x_star, 4 * x_star)
    for x in samples:
        if objective_fourth_power(nu, x) < h_star:
            raise AssertionError("sample objective fell below the exact minimum")
    return {
        "nu": str(nu),
        "x_star": str(x_star),
        "h_min": str(h_star),
        "E_squared_lower_bound_coefficient_over_C4": str(h_star),
    }


def main() -> None:
    results = [verify(F(1, 3)), verify(F(1)), verify(F(5, 2))]
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

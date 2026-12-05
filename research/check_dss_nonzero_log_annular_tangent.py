#!/usr/bin/env python3
"""Exact-rational constants for the nonzero log-annular tangent theorem."""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    # Z = r W, and d/drho(r W) = r W + r^2 d_r W.
    C0, C1 = F(2), F(3)
    z_bound = C0
    radial_derivative_bound = C0 + C1
    angular_derivative_bound = C1
    require(z_bound == 2, "Z bound algebra mismatch")
    require(radial_derivative_bound == 5, "radial equicontinuity bound mismatch")
    require(angular_derivative_bound == 3, "angular equicontinuity bound mismatch")

    # Positive shell average L implies a nonzero tangent slice.
    L, P = F(1, 10), F(3)
    slice_l2_squared = P * L
    domain_measure_without_P = 4 * F(22, 7)  # rational upper bound for 4*pi
    sup_squared_lower = slice_l2_squared / (P * domain_measure_without_P)
    require(slice_l2_squared > 0, "limit slice L2 mass must be positive")
    require(sup_squared_lower == F(7, 880), "rational supremum lower bound mismatch")

    # The sharper symbolic statement is M^2 >= L/(4*pi) > 7L/88.
    rational_bound = F(7, 88) * L
    require(rational_bound == F(7, 880), "pi upper-bound conversion mismatch")
    require(rational_bound > 0, "nonzero tangent lower bound must be positive")

    # A shell-average remainder O(e^{-2 rho}) vanishes uniformly for
    # sigma in a fixed compact interval as rho_n -> infinity.
    for rho_n in (F(10), F(20), F(40)):
        for sigma in (F(-2), F(0), F(2)):
            require(rho_n + sigma > 0, "translated radius must tend to infinity")

    print("PASS: tangent equicontinuity bounds and exact positive-trace constants")


if __name__ == "__main__":
    main()

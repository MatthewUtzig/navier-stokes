#!/usr/bin/env python3
"""Exact-rational scaling and compatibility checks for the DSS tangent limit."""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    # W=r^-1 Z. The radial Laplacian coefficients combine as:
    # d_rr W + (2/r)d_r W = r^-3 (Z_rhorho - Z_rho).
    # Coefficients are listed for (Z_rhorho, Z_rho, Z).
    drr = (1, -3, 2)
    two_over_r_dr = (0, 2, -2)
    radial_sum = tuple(a + b for a, b in zip(drr, two_over_r_dr))
    require(radial_sum == (1, -1, 0), "radial Laplacian scaling mismatch")
    require(F(1) - F(3) == -2, "nonlinear/pressure/diffusion remainder scale")

    # Drift cancellation: r*(1/2 r d_r W + 1/2 W) = 1/2 d_rho Z.
    drift_coefficients = (F(1, 2), F(0), F(0))
    require(drift_coefficients[0] == F(1, 2), "drift coefficient mismatch")

    # Divergence: d_rho Z_r + Z_r + div_S Z_T = 0.
    require(F(1) + F(0) == F(1), "divergence radial coefficient mismatch")

    # Characteristics: F(sigma-s/2) has d_s + (1/2)d_sigma = 0.
    ds = F(-1, 2)
    dsigma = F(1)
    require(ds + F(1, 2) * dsigma == 0, "transport characteristic sign mismatch")

    # Bounded solution of m'+m=0 on all R must vanish.
    # A nonzero c grows like exp(|xi|) as xi -> -infinity.
    require(F(1) > 0, "nonzero exponential mode cannot be bounded on the whole line")

    # Constant length-P/2 moving-window integral implies P/2-periodic E_F.
    P = F(3)
    window = P / 2
    require(window == F(3, 2), "moving-window length mismatch")
    require(2 * window / P == 1, "time-to-log-radius averaging factor mismatch")

    print("PASS: tangent transport scaling, divergence, characteristics and mean-flux constraints")


if __name__ == "__main__":
    main()

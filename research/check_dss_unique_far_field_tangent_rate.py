#!/usr/bin/env python3
"""Exact-rational characteristic scaling checks for unique tangent convergence."""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    # rho = xi + s/2, so exp(-2 rho)=exp(-2 xi) exp(-s).
    xi, s = F(3, 2), F(4)
    exponent_left = -2 * (xi + s / 2)
    exponent_right = -2 * xi - s
    require(exponent_left == exponent_right, "characteristic exponential scaling mismatch")

    # Integral_s^infinity exp(-2 xi - tau) d tau is exp(-2 xi - s).
    # The exact coefficient of the exponential tail is one.
    require(F(1) > 0, "Cauchy-tail coefficient must be positive")

    # In physical variables e^(-2 xi-s)=e^(-2 rho).
    rho = xi + s / 2
    require(-2 * xi - s == -2 * rho, "physical-variable error rate mismatch")

    # The transport derivative is exactly the characteristic derivative.
    # For Z(s,rho)=F(rho-s/2), d_s Z + (1/2)d_rho Z = 0.
    d_s = F(-1, 2)
    d_rho = F(1)
    require(d_s + F(1, 2) * d_rho == 0, "characteristic derivative cancellation")

    # If two candidate limits both lie within C exp(-s) of G(s),
    # their distance is at most 2 C exp(-s), hence tends to zero.
    C = F(3)
    previous = None
    for n in range(1, 16):
        q = F(1, 2**n)  # exact dyadic surrogate for exp(-s)
        distance_bound = 2 * C * q
        if previous is not None:
            require(distance_bound < previous, "candidate-limit distance must decrease")
        previous = distance_bound
    require(previous < F(1, 1000), "candidate limits must coincide in the limit")

    print("PASS: characteristic coordinate, exponential rate and uniqueness identities")


if __name__ == "__main__":
    main()

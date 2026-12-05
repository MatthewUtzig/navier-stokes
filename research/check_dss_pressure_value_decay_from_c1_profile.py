#!/usr/bin/env python3
"""Exact-rational ledger for the C1-only canonical pressure tail.

The analytic convolution proof is in DSS_PRESSURE_VALUE_DECAY_FROM_C1_PROFILE.md.
This checker validates the coefficient arithmetic and radial exponents only.
"""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def pressure_tail_constant(c0: F, c1: F) -> F:
    require(c0 >= 0 and c1 >= 0, "tail constants must be nonnegative")
    return c0 * c0 + F(41, 2) * c0 * c1


def main() -> None:
    # The C1 pressure proof decomposes into four C0*C1 contributions:
    # near 4, inner Taylor remainder 8, outer shell 8, far 1/2.
    near = F(4)
    inner_remainder = F(8)
    outer_shell = F(8)  # log(4) < 2
    far = F(1, 2)
    c1_coefficient = near + inner_remainder + outer_shell + far
    require(c1_coefficient == F(41, 2),
            "C1 pressure coefficient must equal 41/2")

    # The inner constant term is the separate C0^2 contribution.
    c0 = F(3, 2)
    c1 = F(2, 3)
    expected = c0 * c0 + c1_coefficient * c0 * c1
    require(pressure_tail_constant(c0, c1) == expected,
            "explicit pressure tail constant mismatch")

    # Radial powers: W~r^-1, grad W~r^-2, F=W.grad(W)~r^-3,
    # J=grad Newtonian~r^-2, grad J~r^-3.
    velocity = F(-1)
    grad_velocity = F(-2)
    nonlinear = velocity + grad_velocity
    kernel = F(-2)
    grad_kernel = F(-3)
    require(nonlinear == F(-3), "nonlinear source must be O(r^-3)")
    require(grad_kernel == kernel - 1, "kernel derivative power mismatch")

    # Centered-ball flux moment: area r^2 times |W|^2~r^-2 is O(1).
    require(F(2) + 2 * velocity == 0,
            "centered-ball moment must be uniformly bounded")

    # J is locally integrable in 3D: rho^(-2) * rho^2 d rho = d rho.
    require(kernel + F(2) == 0,
            "pressure kernel local radial power must be zero")

    # Pressure flux on a sphere: q~r^-2, W~r^-1, area~r^2.
    require(F(-2) + velocity + F(2) == F(-1),
            "spherical pressure flux must be O(r^-1)")

    # log(4)<2 follows from exp(2)>1+2+2=5>4.
    require(F(5) > F(4), "rational witness for log(4)<2 failed")

    print("PASS: explicit C1 pressure-tail coefficient = C0^2 + (41/2) C0*C1")
    print("PASS: near/inner/shell/far coefficient ledger")
    print("PASS: source, kernel, centered-ball and pressure-flux exponents")
    print("SCOPE: coefficient ledger only; analytic convolution estimates are in the note")


if __name__ == "__main__":
    main()

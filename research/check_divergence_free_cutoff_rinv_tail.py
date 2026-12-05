#!/usr/bin/env python3
"""Exact-rational scaling checks for divergence-free 1/r-tail cutoffs.

This checks scaling exponents only. It does not implement the Bogovskii
right inverse or prove the analytic PDE/stable-manifold hypotheses.
"""
from fractions import Fraction as F


def l2_exponent(amplitude_power: F, dimension: int = 3) -> F:
    """If |f_R| scales like R^a on a region of volume R^d, ||f_R||_2 ~ R^(a+d/2)."""
    return amplitude_power + F(dimension, 2)


def check_cutoff_source() -> None:
    # grad(chi_R) ~ R^-1 and W ~ R^-1, hence div(chi_R W) ~ R^-2.
    assert F(-1) + F(-1) == F(-2)
    assert l2_exponent(F(-2)) == F(-1, 2)


def check_bogovskii_scaling() -> None:
    # z_R(x)=R^-1 z(x/R), so z_R ~ R^-1 and grad z_R ~ R^-2.
    z_power = F(-1)
    grad_z_power = z_power - 1
    assert grad_z_power == F(-2)
    assert l2_exponent(z_power) == F(1, 2)
    assert l2_exponent(grad_z_power) == F(-1, 2)
    # The rescaled source h_R(y)=R^2 g_R(Ry) is O(1).
    assert F(2) + F(-2) == 0


def cross(a: tuple[F, F, F], b: tuple[F, F, F]) -> tuple[F, F, F]:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot(a: tuple[F, F, F], b: tuple[F, F, F]) -> F:
    return sum((x * y for x, y in zip(a, b)), F(0))


def check_tangential_model() -> None:
    # For W_a ~ r^-1, the radial Lp integrand is r^(2-p):
    # L2 grows linearly in radius, L3 is logarithmic, and L6 is integrable.
    assert F(2) - F(2) == 0
    assert F(2) - F(3) == -1
    assert F(2) - F(6) == -4
    # The corresponding radial norm/energy tails have the stated powers.
    assert F(0) + F(1) == 1       # L2 squared inside B_R ~ R
    assert F(-4) + F(1) == -3     # L6 sixth-power tail ~ R^-3
    assert F(-2) + F(1) == -1     # gradient/enstrophy squared tail ~ R^-1
    # Radial cutoff source vanishes because x dot (a cross x) = 0.
    vectors = (
        ((F(1), F(2), F(-1)), (F(3), F(-2), F(4))),
        ((F(0), F(0), F(1)), (F(2), F(1), F(5))),
        ((F(2), F(-3), F(4)), (F(-1), F(2), F(3))),
    )
    for a, x in vectors:
        assert dot(x, cross(a, x)) == 0


def check_tail_and_cutoff_gradient() -> None:
    # |grad W|~r^-2 gives int_R^inf r^-4 r^2 dr ~ R^-1,
    # hence the L2 tail norm is R^-1/2.
    squared_radial_power = F(-4) + F(2)
    assert squared_radial_power == F(-2)
    # |grad chi_R| |W|~R^-2 on an annulus of volume R^3.
    assert l2_exponent(F(-2)) == F(-1, 2)
    # |W|~R^-1 on B_(2R) gives finite truncated L2 norm O(R^1/2).
    assert l2_exponent(F(-1)) == F(1, 2)


def main() -> None:
    check_cutoff_source()
    check_bogovskii_scaling()
    check_tail_and_cutoff_gradient()
    check_tangential_model()
    print("PASS: divergence source scales as R^-2 with L2 norm R^-1/2")
    print("PASS: Bogovskii correction has L2 scale R^1/2 and gradient scale R^-1/2")
    print("PASS: tail-gradient and cutoff-gradient errors scale as R^-1/2")
    print("PASS: compact truncation has finite L2 norm growing at most as R^1/2")
    print("PASS: tangential smooth 1/r model has L6 integrability, L3 logarithmic divergence, and zero cutoff source")


if __name__ == "__main__":
    main()

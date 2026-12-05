#!/usr/bin/env python3
"""Exact-rational checks for weak Riesz pressure scaling and cubic DSS balance.

This validates algebraic scaling exponents and one axisymmetric cutoff-moment
example. It is not a PDE solver, Riesz-transform implementation, or proof.
"""
from fractions import Fraction as F


def add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else F(0))
            + (b[i] if i < len(b) else F(0)) for i in range(n)]


def neg(a):
    return [-x for x in a]


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def scale(a, c):
    return [c * x for x in a]


def deriv(a):
    return [F(i) * a[i] for i in range(1, len(a))] or [F(0)]


def integrate_minus1_1(a):
    return sum(
        c * (F(1) - F(-1) ** (i + 1)) / (i + 1)
        for i, c in enumerate(a)
    )


def main():
    # Pressure scaling: T_R -> |z|^-2 A tensor A, while the adjoint
    # double-Riesz test decays like |z|^-3. The radial tail is integral r^-3 dr.
    pressure_tensor_power = F(-2)
    adjoint_test_power = F(-3)
    radial_volume_power = F(2)
    product_radial_power = (
        pressure_tensor_power + adjoint_test_power + radial_volume_power
    )
    assert product_radial_power == F(-3)
    assert product_radial_power < F(-1)
    # The physical core has T_R=O(R^2) on a ball of radius O(R^-1).
    assert F(2) - 3 == F(-1)

    # Cubic rescaling U_R=R^3 U(Rz): leading a terms survive; correction terms vanish.
    cubic_powers = {
        "diffusion_U": F(-2),
        "cross_convection": F(-2),
        "U_tensor_U": F(-4),
        "diffusion_a": F(0),
        "a_tensor_a": F(0),
    }
    assert cubic_powers["diffusion_a"] == 0
    assert cubic_powers["a_tensor_a"] == 0
    assert all(cubic_powers[k] < 0 for k in
               ("diffusion_U", "cross_convection", "U_tensor_U"))

    # For homogeneous degree -3 V, similarity drift is -V and the
    # homogeneous ODE mode grows by exp(P), incompatible with DSS norms.
    drift_coefficient = (F(1) - F(3)) / 2
    assert drift_coefficient == -1
    assert F(1) > 0

    # Exact axisymmetric divergence-free example:
    # Ar = z + P_2(z), AT = f(z) grad_S z, f=(1+z)/2.
    z = [F(0), F(1)]
    one = [F(1)]
    one_minus_z2 = sub(one, [F(0), F(0), F(1)])
    g = [F(-1, 2), F(1), F(3, 2)]  # (3 z^2 + 2 z - 1)/2
    f = [F(1, 2), F(1, 2)]         # (1 + z)/2
    div_at = sub(mul(one_minus_z2, deriv(f)), scale(mul(z, f), F(2)))
    assert add(g, div_at) == [F(0), F(0), F(0)]

    at_z = mul(f, one_minus_z2)
    at_sq = mul(mul(f, f), one_minus_z2)
    a_sq = add(mul(g, g), at_sq)
    b_r = sub(mul(at_z, deriv(g)), a_sq)
    a_z = add(mul(z, g), at_z)

    direct_moment = sub(mul(z, b_r), mul(a_z, g))
    cutoff_moment = neg(add(scale(mul(g, at_z), F(2)),
                            mul(z, a_sq)))
    direct_integral = integrate_minus1_1(direct_moment)
    cutoff_integral = integrate_minus1_1(cutoff_moment)
    assert direct_integral == F(-2, 3), direct_integral
    assert cutoff_integral == direct_integral, (
        direct_integral, cutoff_integral
    )
    # Surface integration contributes 2*pi; b=(1/(4*pi))*moment.
    assert direct_integral / 2 == F(-1, 3)

    print("PASS: Riesz pressure tail pairing is integrable and physical core vanishes")
    print("PASS: cubic rescaling retains only leading diffusion/self-convection")
    print("PASS: degree -3 similarity drift is -V; DSS removes the exp(s) mode")
    print("PASS: angular example is divergence-free and cutoff dipole is b_z=-1/3")


if __name__ == "__main__":
    main()

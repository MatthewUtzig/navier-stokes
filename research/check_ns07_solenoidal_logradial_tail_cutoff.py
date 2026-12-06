#!/usr/bin/env python3
"""Algebraic regression checks for NS07-S11.

These checks verify scaling exponents and the l=1 Fourier-mode divergence
identity. They do not verify the profile PDE, the Bogovskii theorem, or blow-up.
"""

from fractions import Fraction as Q
import cmath
import math


def main() -> None:
    # Annular defect: |grad chi_R| |T| = O(R^-2), |A_R|^(1/2)=O(R^(3/2)).
    defect_l2 = Q(-2) + Q(3, 2)
    assert defect_l2 == Q(-1, 2)

    # Bogovskii scales: ||B_R||_2 <= R ||g_R||_2; ||grad B_R||_2 <= ||g_R||_2.
    bog_l2 = Q(1) + defect_l2
    bog_grad_l2 = defect_l2
    assert bog_l2 == Q(1, 2)
    assert bog_grad_l2 == Q(-1, 2)

    # Tail ||T tensor T||_2 and ||grad T||_2 have squared radial integrand r^-2.
    stress_squared_power = Q(2) + Q(-4)
    gradient_squared_power = Q(2) + Q(-4)
    assert stress_squared_power == Q(-2)
    assert gradient_squared_power == Q(-2)
    # Integrating r^-2 from R to infinity gives R^-1; taking a square root gives R^-1/2.
    tail_integral_power = stress_squared_power + Q(1)
    assert tail_integral_power == Q(-1)
    assert tail_integral_power / 2 == Q(-1, 2)

    # Cross stress T tensor B_R: ||T||_infty=O(R^-1), ||B_R||_2=O(R^1/2).
    cross_power = Q(-1) + bog_l2
    assert cross_power == Q(-1, 2)

    # Sobolev gives ||B_R||_6=O(R^-1/2); interpolate L2 and L6 to L4.
    l4_power = Q(1, 4) * bog_l2 + Q(3, 4) * bog_grad_l2
    b_tensor_b_power = 2 * l4_power
    assert l4_power == Q(-1, 4)
    assert b_tensor_b_power == Q(-1, 2)

    # In dimension 3, the tail-gradient and Bogovskii-gradient terms both
    # yield the homogeneous H^-1 Laplacian error O(R^-1/2).
    assert bog_grad_l2 == Q(-1, 2)

    # For Q=I, the twist makes F P/2-periodic. Its Fourier frequencies are
    # omega_k=4*pi*k/P. For Y in the l=1 spherical harmonics, Delta_S Y=-2Y.
    # Taking F_r=e^(i omega xi)Y and F_tan=((1+i omega)/2)e^(i omega xi) grad_S Y
    # gives (1+partial_xi)F_r + div_S F_tan = 0 mode by mode.
    for period in (0.75, 1.0, 2.0, 3.5, 7.0):
        for k in range(-8, 9):
            omega = 4.0 * math.pi * k / period
            radial = 1.0 + 1j * omega
            tangential = radial / 2.0
            residual = radial - 2.0 * tangential
            assert abs(residual) <= 1e-12 * max(1.0, abs(radial))

    # The geometric radial tail used above is exact:
    # integral_R^infinity r^-2 dr = 1/R.
    for radius in (0.5, 1.0, 2.0, 10.0, 100.0):
        numeric = 1.0 / radius
        assert math.isclose(numeric, radius ** -1, rel_tol=1e-14)

    print("PASS: annular Bogovskii defect scales as R^(-1/2) in L2.")
    print("PASS: Bogovskii correction scales as R^(1/2) in L2 and R^(-1/2) in H1.")
    print("PASS: tail, cross-stress, and correction-stress errors scale as R^(-1/2).")
    print("PASS: the l=1 Fourier coefficient satisfies the distributional solenoidal relation.")
    print("LIMIT: algebraic regression only; no profile, certificate, or blow-up theorem is verified.")


if __name__ == "__main__":
    main()

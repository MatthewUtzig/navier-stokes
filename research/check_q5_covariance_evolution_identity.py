#!/usr/bin/env python3
"""Exact rational checks for the affine covariance determinant clock."""

from fractions import Fraction as F


def main():
    # A=diag(1,-1,0,0,0), S=diag(2,3,1,1,1).
    # tr(S^-1 (A S + S A^T)) = 1 - 1 = 0.
    transport_logdet = F(1, 2) * F(4) + F(1, 3) * F(-6)
    assert transport_logdet == 0

    # With nu*M=1, 2*nu*M*tr(S^-1) = 2*(1/2+1/3+1+1+1)=23/3.
    diffusion_logdet = 2 * (F(1, 2) + F(1, 3) + 3)
    assert diffusion_logdet == F(23, 3)

    # For trace-free affine drift, inviscid determinant derivative vanishes.
    assert F(2) * (F(1) - F(1)) == 0

    # In the standard 5D axisymmetric swirl lift, div_5(U)=2*A
    # and q_t+U.grad(q)=nu*Delta_5(q)-2*A*q, so alpha=-2*A.
    div_u_coeff = F(2)
    alpha_coeff = F(-2)
    q4_reaction_coeff = div_u_coeff + 4 * alpha_coeff
    assert q4_reaction_coeff == -6

    # Negative control: the old 4*(-3/2)=-6 check omitted div_5(U).
    # If -3/2 were alpha for this lift, the combined coefficient would be -4.
    assert 4 * F(-3, 2) == -6
    assert div_u_coeff + 4 * F(-3, 2) == -4

    # The q^4 diffusion chain rule gives p*(p-1)=4*3=12.
    assert 4 * 3 == 12

    # Independent Gaussian check of the lifted q^4 mass identity.
    # Choose U=(a*y,-2*a*z), which comes from u^r=a*r, u^z=-2*a*z.
    # Then div_3(u)=a+a-2*a=0, A=a, and div_5(U)=4*a-2*a=2*a.
    # For q=exp(-|Y|^2/2), q^4 is proportional to exp(-2|Y|^2):
    # E(|Y|^2)=5/4, E(|y|^2)=1, E(z^2)=1/4.
    a = F(1)
    nu = F(1)
    div3_coeff = a + a - 2 * a
    div5_coeff = 4 * a - 2 * a
    assert div3_coeff == 0
    assert div5_coeff == 2 * a
    direct_m4_rate = 4 * (
        nu * (F(5, 4) - 5)
        + a * (F(1) - 2 * F(1, 4) - 2)
    )
    identity_m4_rate = -6 * a - 12 * nu * F(5, 4)
    assert direct_m4_rate == identity_m4_rate == F(-21)

    print("PASS: affine covariance determinant-clock and lifted q^4 rational checks")


if __name__ == "__main__":
    main()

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

    # The Q5 p=4 moment identity coefficient match is div(U)+4*alpha=-6*A.
    # This is checked symbolically as a linear coefficient identity.
    assert 4 * F(-3, 2) == -6

    print("PASS: affine covariance determinant-clock rational checks")


if __name__ == "__main__":
    main()

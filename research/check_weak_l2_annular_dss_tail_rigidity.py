#!/usr/bin/env python3
"""Exact-rational bookkeeping checks for weak-L2 annular DSS tail rigidity."""
from fractions import Fraction as F


def potter_convection_power(alpha: F, epsilon: F) -> F:
    """Power in L(R) R^(-1-alpha) after L(R)=O(R^epsilon)."""
    return epsilon - 1 - alpha


def homogeneous_potential_degree(alpha: F) -> F:
    return F(1) - alpha


def spherical_harmonic_eigenvalue(degree: F) -> F:
    return degree * (degree + 1)


def monodromy_exponent(alpha: F, period: F) -> F:
    return -(F(1) - alpha) * period / 2


def normalized_residual_power(
    alpha: F, reciprocal_p: F, annular_norm_power: F
) -> F:
    """Power in R^(alpha-3/p) L(R)^(-1) ||residual||_Lp(R K)."""
    return alpha - 3 * reciprocal_p + annular_norm_power


def main() -> None:
    sample_alphas = (
        F(1, 4), F(1, 2), F(3, 4), F(1), F(5, 4),
        F(3, 2), F(7, 4), F(2), F(9, 4), F(5, 2),
        F(11, 4), F(3), F(4),
    )

    # Potter's bound with epsilon=(1+alpha)/2 makes the nonlinear
    # coefficient L(R) R^(-1-alpha) decay for every alpha>0.
    for alpha in sample_alphas:
        epsilon = (1 + alpha) / 2
        assert potter_convection_power(alpha, epsilon) == -(1 + alpha) / 2
        assert potter_convection_power(alpha, epsilon) < 0
    assert F(-2) < 0  # diffusion coefficient R^(-2)

    # The normalized residual Lp norm has the exact change-of-scale power.
    # If residual=O(r^(-beta) L(r)), the remaining power is alpha-beta.
    for alpha in sample_alphas:
        for reciprocal_p in (F(1), F(1, 2), F(1, 3), F(0)):
            for beta, expected in (
                (alpha + F(1, 4), F(-1, 4)),
                (alpha, F(0)),
                (alpha - F(1, 4), F(1, 4)),
            ):
                annular_power = 3 * reciprocal_p - beta
                assert normalized_residual_power(
                    alpha, reciprocal_p, annular_power
                ) == expected

    # The orthogonal monodromy multiplier differs from one exactly
    # away from the critical alpha=1 branch.
    for alpha in sample_alphas:
        exponent = monodromy_exponent(alpha, F(2))
        assert (exponent == 0) == (alpha == 1)

    # Harmonic-potential spectrum: k=1-alpha and k(k+1)=ell(ell+1).
    assert homogeneous_potential_degree(F(3, 2)) == F(-1, 2)
    assert spherical_harmonic_eigenvalue(F(-1, 2)) == F(-1, 4)
    assert spherical_harmonic_eigenvalue(F(-1, 2)) < 0

    # The alpha=2 mode is the radial monopole (ell=0), removed by flux.
    assert homogeneous_potential_degree(F(2)) == F(-1)
    assert spherical_harmonic_eigenvalue(F(-1)) == 0

    # The first non-monopole harmonic-gradient tail is alpha=3 (ell=1).
    for ell in range(1, 12):
        alpha = F(ell + 2)
        degree = homogeneous_potential_degree(alpha)
        assert degree == -ell - 1
        assert spherical_harmonic_eigenvalue(degree) == ell * (ell + 1)

    # No nonzero harmonic-gradient mode exists in 0<alpha<3 except
    # alpha=2's monopole; alpha=1 is the separate vortical branch.
    for alpha in (
        F(1, 4), F(1, 2), F(3, 4),
        F(5, 4), F(3, 2), F(7, 4),
        F(9, 4), F(5, 2), F(11, 4),
    ):
        eigenvalue = spherical_harmonic_eigenvalue(
            homogeneous_potential_degree(alpha)
        )
        assert eigenvalue < 2
        if F(1) < alpha < F(2):
            assert eigenvalue < 0
        else:
            assert 0 < eigenvalue < 2

    print("PASS: Potter decay and diffusion rescaling")
    print("PASS: weak-L2 residual normalization for p=1,2,3,infinity")
    print("PASS: DSS monodromy exponent")
    print("PASS: alpha=3/2 harmonic obstruction")
    print("PASS: global zero-flux removal of the alpha=2 monopole")
    print("PASS: first admissible non-monopole harmonic exponent alpha=3")
    print("NOTE: these checks audit exact exponents only; see the proof note.")


if __name__ == "__main__":
    main()

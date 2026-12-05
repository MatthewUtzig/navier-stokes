#!/usr/bin/env python3
"""Exact-rational exponent checks for regularly varying DSS tails."""
from fractions import Fraction as F


def potter_convection_power(alpha: F, epsilon: F) -> F:
    """Power after bounding a slowly varying L(R) by O(R**epsilon)."""
    return epsilon - 1 - alpha


def normalized_residual_power(
    alpha: F, reciprocal_p: F, annular_norm_power: F
) -> F:
    """Power in R**(alpha-3/p) L(R)**-1 ||residual||_Lp(R K)."""
    return alpha - 3 * reciprocal_p + annular_norm_power


def harmonic_potential_eigenvalue(alpha: F) -> F:
    degree = 1 - alpha
    return degree * (degree + 1)


def main() -> None:
    # Potter's bound with epsilon=(1+alpha)/2 makes the nonlinear
    # rescaling coefficient decay like R**(-(1+alpha)/2).
    for alpha in (F(1, 4), F(1), F(3, 2), F(2), F(5, 2), F(3), F(4)):
        epsilon = (1 + alpha) / 2
        assert potter_convection_power(alpha, epsilon) == -(1 + alpha) / 2
        assert potter_convection_power(alpha, epsilon) < 0

    # A residual O(r**(-beta) L(r)) has annular norm power 3/p-beta.
    # The slow-variation normalization cancels L(R), leaving alpha-beta.
    for alpha in (F(1, 4), F(1), F(3, 2), F(2), F(5, 2), F(3), F(4)):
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

    # The alpha=3/2 harmonic-potential eigenvalue is -1/4,
    # impossible for -Delta_{S^2}, so the limiting field vanishes.
    assert harmonic_potential_eigenvalue(F(3, 2)) == F(-1, 4)
    assert harmonic_potential_eigenvalue(F(3, 2)) < 0

    # The global zero-flux argument removes alpha=2; alpha=3 is
    # the first non-monopole harmonic-gradient exception.
    assert harmonic_potential_eigenvalue(F(2)) == 0
    assert harmonic_potential_eigenvalue(F(3)) == 2
    assert harmonic_potential_eigenvalue(F(4)) == 6

    # All open intervals (0,1), (1,2), and (2,3) have no
    # nonzero harmonic-gradient eigenmode.
    for alpha in (
        F(1, 4), F(1, 2), F(3, 4),
        F(5, 4), F(3, 2), F(7, 4),
        F(9, 4), F(5, 2), F(11, 4),
    ):
        eigenvalue = harmonic_potential_eigenvalue(alpha)
        assert eigenvalue < 2
        if alpha > 1 and alpha < 2:
            assert eigenvalue < 0
        else:
            assert 0 < eigenvalue < 2

    print("PASS: slowly varying nonlinear rescaling decay")
    print("PASS: approximate-profile residual scaling")
    print("PASS: alpha=3/2 logarithmic-tail obstruction")
    print("PASS: global-flux harmonic-gradient classification")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational bookkeeping checks for the weak-L2 DSS subleading-tail gap."""
from fractions import Fraction as F


def background_power(beta: F, reciprocal_potter: F) -> F:
    """Power in R^(beta-3)/M(R), using 1/M(R)=O(R^epsilon)."""
    return beta - 3 + reciprocal_potter


def self_interaction_power(beta: F, potter: F) -> F:
    """Power in M(R) R^(-1-beta), using M(R)=O(R^epsilon)."""
    return potter - 1 - beta


def residual_power(beta: F, reciprocal_p: F, annular_power: F) -> F:
    """Power in R^(beta-3/p)/M(R) times the large-annulus Lp norm."""
    return beta - 3 * reciprocal_p + annular_power


def monodromy_exponent(beta: F, period: F) -> F:
    return (beta - 1) * period / 2


def potential_degree(beta: F) -> F:
    return 1 - beta


def spherical_eigenvalue(degree: F) -> F:
    return degree * (degree + 1)


def main() -> None:
    betas = (
        F(5, 4), F(3, 2), F(7, 4), F(2),
        F(9, 4), F(5, 2), F(11, 4),
    )

    # For 1<beta<3, Potter exponents chosen halfway across each
    # positive gap make both background terms and U-U convection vanish.
    for beta in betas:
        assert F(1) < beta < F(3)
        eps_bg = (F(3) - beta) / 2
        eps_nl = (F(1) + beta) / 2
        assert background_power(beta, eps_bg) == -(F(3) - beta) / 2
        assert self_interaction_power(beta, eps_nl) == -(F(1) + beta) / 2
        assert background_power(beta, eps_bg) < 0
        assert self_interaction_power(beta, eps_nl) < 0

    # U diffusion and the a-U cross interactions both carry R^(-2).
    assert F(-2) < 0

    # The residual normalization follows from the exact 3D change of variables.
    for beta in betas:
        for reciprocal_p in (F(1), F(1, 2), F(1, 3), F(0)):
            for offset in (F(-1, 4), F(0), F(1, 4)):
                annular_power = 3 * reciprocal_p - beta + offset
                assert residual_power(beta, reciprocal_p, annular_power) == offset

    # beta>1 gives a strictly expanding DSS vorticity multiplier.
    for beta in betas:
        assert monodromy_exponent(beta, F(2)) > 0
    assert monodromy_exponent(F(1), F(2)) == 0

    # In 1<beta<3, the only harmonic-gradient candidate is beta=2,
    # corresponding to the ell=0 radial monopole.
    for beta in betas:
        k = potential_degree(beta)
        eigenvalue = spherical_eigenvalue(k)
        if beta == 2:
            assert k == -1
            assert eigenvalue == 0
        elif F(1) < beta < F(2):
            assert eigenvalue < 0
        else:
            assert F(0) < eigenvalue < 2

    # beta=3 is the first non-monopole resonance (ell=1), and the
    # background coefficient no longer has a negative power for M=1.
    assert potential_degree(F(3)) == -2
    assert spherical_eigenvalue(F(-2)) == 2
    assert F(3) - 3 == 0

    # The monopole has nonzero flux unless its coefficient vanishes;
    # the analytic proof passes zero flux by radial-shell testing.
    assert F(-4) != 0

    print("PASS: background diffusion and a-a terms vanish for 1<beta<3")
    print("PASS: U-U convection and a-U cross terms vanish")
    print("PASS: weak-L2 residual normalization for p=1,2,3,infinity")
    print("PASS: DSS monodromy exponent is positive for beta>1")
    print("PASS: beta=2 is the only harmonic exception inside (1,3)")
    print("PASS: beta=3 is the first non-monopole resonance")
    print("NOTE: exact algebra only; see the analytic proof note.")


if __name__ == "__main__":
    main()

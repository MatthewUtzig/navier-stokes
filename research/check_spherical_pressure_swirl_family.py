#!/usr/bin/env python3
"""Exact rational check of the axisymmetric swirl pressure Fredholm projection.

For A=f(theta)e_phi, f=sin(theta)*(1+alpha*cos(theta)),
G_A=-2*(1+alpha*c)*(1+alpha*c**3).
The axial l=1 projection is 2*pi*integral_{-1}^1 G_A*c dc
= -64*pi*alpha/15. We check the rational coefficient after removing pi.
This is an exact angular compatibility test, not a profile solver.
"""
from fractions import Fraction as F


def integral_even_power(k: int) -> F:
    """Integral from -1 to 1 of c**k dc."""
    if k % 2:
        return F(0)
    return F(2, k + 1)


def axial_dipole_over_pi(alpha: F) -> F:
    # dS azimuthal integration contributes 2*pi.
    # G*c = -2*(c + alpha*c**2 + alpha*c**4 + alpha**2*c**5).
    integral = -2 * (
        integral_even_power(1)
        + alpha * integral_even_power(2)
        + alpha * integral_even_power(4)
        + alpha**2 * integral_even_power(5)
    )
    return 2 * integral


def main() -> None:
    for alpha in (F(-2), F(-1), F(-1, 3), F(0), F(1, 7), F(1), F(3)):
        observed = axial_dipole_over_pi(alpha)
        expected = -F(64, 15) * alpha
        assert observed == expected, (alpha, observed, expected)
        if alpha == 0:
            assert observed == 0
        else:
            assert observed != 0
    # For alpha=0, G=-2 is constant and Q=-1 solves (Delta_S2+2)Q=G.
    assert 2 * F(-1) == F(-2)
    print("PASS: exact axial l=1 projection is -64*pi*alpha/15")
    print("PASS: Fredholm compatibility holds in this family iff alpha=0")
    print("PASS: alpha=0 has constant angular pressure solution Q=-1")
    print("SCOPE: smooth divergence-free homogeneous tail only; no DSS profile or blow-up theorem")


if __name__ == "__main__":
    main()

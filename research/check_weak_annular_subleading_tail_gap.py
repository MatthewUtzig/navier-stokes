#!/usr/bin/env python3
"""Exact-rational scaling audit for the weak-annular subleading-tail gap.

This checks algebraic powers and the harmonic/flux classification used in
WEAK_ANNULAR_SUBLEADING_TAIL_GAP.md. It is not a PDE solver or proof checker.
"""
from fractions import Fraction as F


def normalized_powers(beta: F) -> dict[str, F]:
    """Powers of R after division by R**(3-beta) in the weak annular test."""
    return {
        "diffusion_U": F(-2),
        "diffusion_a": beta - 3,
        "convection_a_a": beta - 3,
        "convection_a_U": F(-2),
        "convection_U_U": -1 - beta,
    }


def allowed_harmonic_beta(ell: int) -> F:
    """Negative-degree harmonic scalar mode: k=-ell-1=1-beta."""
    return F(ell + 2)


def normalized_monopole_flux(c: F) -> F:
    """Flux of grad(c/r) divided by 4*pi on the unit sphere."""
    return -c


def main() -> None:
    samples = (
        F(5, 4),
        F(3, 2),
        F(7, 4),
        F(2),
        F(9, 4),
        F(5, 2),
        F(11, 4),
    )
    for beta in samples:
        assert 1 < beta < 3
        powers = normalized_powers(beta)
        assert all(power < 0 for power in powers.values()), (beta, powers)

    # At beta=3 the background diffusion and self-convection survive.
    assert normalized_powers(F(3))["diffusion_a"] == 0
    assert normalized_powers(F(3))["convection_a_a"] == 0

    # In 1<beta<3 the only negative-degree harmonic potential mode is beta=2.
    modes = [allowed_harmonic_beta(ell) for ell in range(4)]
    assert modes == [F(2), F(3), F(4), F(5)]
    assert [beta for beta in modes if 1 < beta < 3] == [F(2)]

    # beta=2 is the monopole grad(c/r); zero global flux forces c=0.
    assert normalized_monopole_flux(F(1)) == F(-1)
    assert normalized_monopole_flux(F(0)) == 0

    # DSS/ODE contradiction: for beta>1 the curl norm growth exponent is positive.
    for beta in samples:
        assert (beta - 1) / 2 > 0

    print("PASS: exact normalized annular powers vanish for 1 < beta < 3")
    print("PASS: beta=3 is the first order retaining background diffusion/convection")
    print("PASS: only harmonic exception in 1 < beta < 3 is the beta=2 monopole")
    print("PASS: zero global flux removes the beta=2 monopole")
    print("PASS: DSS norm invariance contradicts the beta>1 curl ODE")


if __name__ == "__main__":
    main()

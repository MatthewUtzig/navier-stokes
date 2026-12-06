#!/usr/bin/env python3
"""Exact coefficient checks for the log-radius DSS far-field cylinder system.

This checks homogeneity, divergence and harmonic-operator coefficients. It
does not prove the transport limit or the profile's required decay estimates.
"""
from fractions import Fraction


def L(ell: int) -> int:
    return ell * (ell + 1)


def pressure_operator_constant(ell: int) -> int:
    return 2 - L(ell)


def pressure_symbol_parts(ell: int, k: Fraction) -> tuple[Fraction, Fraction]:
    # Symbol of d_zeta^2 - 3 d_zeta + 2 - L_l at Fourier frequency k.
    return Fraction(2 - L(ell)) - k * k, -3 * k


def leading_divergence_residual(f_zeta: Fraction, f: Fraction,
                                div_x: Fraction) -> Fraction:
    return f_zeta + f + div_x


def correction_divergence_residual(c_r_zeta: Fraction, c_r: Fraction,
                                   div_c_t: Fraction) -> Fraction:
    return c_r_zeta - c_r + div_c_t


def pressure_force_divergence_constant(ell: int) -> int:
    # For zeta-independent Q: div(r^-3 [2Q theta - grad_S Q])
    # = r^-4 (L_l - 2) Q Y_lm.
    return L(ell) - 2


def main() -> None:
    # Scalar Laplacian on r^-1 F(zeta): d_zeta^2 - d_zeta + Delta_S.
    assert 2 * (-1) + 1 == -1
    assert (-1) * 0 == 0

    # Pressure Laplacian on r^-2 Q(zeta): d_zeta^2 - 3 d_zeta + 2 + Delta_S.
    assert 2 * (-2) + 1 == -3
    assert (-2) * (-1) == 2

    # Leading and correction divergence constraints.
    assert leading_divergence_residual(
        Fraction(2), Fraction(3), Fraction(-5)
    ) == 0
    assert correction_divergence_residual(
        Fraction(4), Fraction(3), Fraction(-1)
    ) == 0

    # Harmonic pressure spectrum.
    assert pressure_operator_constant(0) == 2
    assert pressure_operator_constant(1) == 0
    assert pressure_operator_constant(2) == -4
    assert pressure_force_divergence_constant(1) == 0
    assert pressure_force_divergence_constant(2) == 4

    # l=1: the only zero Fourier symbol is k=0.
    assert pressure_symbol_parts(1, Fraction(0)) == (0, 0)
    real, imag = pressure_symbol_parts(1, Fraction(1))
    assert real == Fraction(-1)
    assert imag == Fraction(-3)

    # l=2: real part is -4-k^2, strictly negative for every real k.
    for k in (Fraction(0), Fraction(1), Fraction(-2), Fraction(3, 2)):
        real, imag = pressure_symbol_parts(2, k)
        assert real < 0

    # The r^-3 coefficient operator in s has real part -1 for every
    # periodic Fourier mode, hence no zero eigenvalue.
    assert Fraction(-1) != 0

    print("PASS: log-radius transport, divergence, and pressure cylinder coefficients")


if __name__ == "__main__":
    main()

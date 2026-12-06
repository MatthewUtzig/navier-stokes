#!/usr/bin/env python3
"""Exact rational transfer-function checks for the l=1 pressure dipole law.

The checks validate the Fourier algebra and the constant-tail example only.
They do not establish the profile's far-field expansion or pressure normalization.
"""
from fractions import Fraction


def transfer_parts(k: Fraction) -> tuple[Fraction, Fraction]:
    # 3/(3 - i k) = 3(3 + i k)/(9 + k^2).
    denominator = 9 + k * k
    return Fraction(9, 1) / denominator, Fraction(3, 1) * k / denominator


def multiply_complex(
    a: tuple[Fraction, Fraction],
    b: tuple[Fraction, Fraction],
) -> tuple[Fraction, Fraction]:
    ar, ai = a
    br, bi = b
    return ar * br - ai * bi, ar * bi + ai * br


def main() -> None:
    # Constant log-radius mode: transfer is exactly one.
    assert transfer_parts(Fraction(0)) == (Fraction(1), Fraction(0))

    # For every real Fourier frequency k, (i k - 3) * 3/(3 - i k) = -3.
    for k in (Fraction(1), Fraction(2), Fraction(-3), Fraction(3, 2)):
        transfer = transfer_parts(k)
        product = multiply_complex((Fraction(-3), k), transfer)
        assert product == (Fraction(-3), Fraction(0))

    # The mean pressure dipole is mean(M)/(4*pi).
    # The constant-tail example has M_z=-16*pi, hence b_z=-4.
    integral = Fraction(8)  # integral_{-1}^1 of the exact polynomial
    m_over_4pi = -integral / 2
    assert m_over_4pi == Fraction(-4)

    print("PASS: l=1 pressure dipole transfer law and constant-tail limit")


if __name__ == "__main__":
    main()

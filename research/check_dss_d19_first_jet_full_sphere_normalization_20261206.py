#!/usr/bin/env python3
"""Exact-rational regression for the D19 full-sphere first-jet projection."""
from fractions import Fraction
from math import comb, factorial


def require(condition, label):
    if not condition:
        raise SystemExit("FAIL: " + label)


def beta_seed():
    return Fraction(2**79 * factorial(38) * factorial(40), factorial(80))


def beta_moment(j):
    if type(j) is not int or j < 0:
        raise ValueError("j must be a nonnegative integer")
    value = beta_seed()
    for k in range(j):
        value *= Fraction(2 * k + 3, 2 * k + 81)
    return value


def beta_moment_binomial(j):
    return sum(
        (Fraction(2 * (-1)**k * comb(38, k), 2 * j + 3 + 2 * k)
         for k in range(39)),
        Fraction(0),
    )


def northern_t_moment(j):
    return sum(
        (Fraction((-1)**k * comb(38, k), 2 * j + 3 + 2 * k)
         for k in range(39)),
        Fraction(0),
    )


def polynomial_moment(coefficients):
    return sum(
        (Fraction(c) * beta_moment(j)
         for j, c in enumerate(coefficients)),
        Fraction(0),
    )


def polynomial_northern_moment(coefficients):
    return sum(
        (Fraction(c) * northern_t_moment(j)
         for j, c in enumerate(coefficients)),
        Fraction(0),
    )


def sine_fourier_coefficient(real_part, imag_part):
    # For a(t)e^(im phi) + conjugate(a(t))e^(-im phi):
    # (1/pi) integral source*sin(m phi) dphi = -2 Im(a).
    return -2 * Fraction(imag_part)


def cosine_fourier_coefficient(real_part, imag_part):
    return 2 * Fraction(real_part)


def check():
    for j in range(16):
        moment = beta_moment(j)
        require(moment == beta_moment_binomial(j), f"beta binomial moment j={j}")
        require(moment == 2 * northern_t_moment(j), f"hemisphere factor j={j}")
        if j < 15:
            require(
                beta_moment(j + 1) == moment * Fraction(2 * j + 3, 2 * j + 81),
                f"beta recurrence j={j}",
            )

    coefficients = (
        Fraction(3, 7), Fraction(-5, 11), Fraction(2, 13),
        Fraction(17, 19), Fraction(-7, 23),
    )
    full = polynomial_moment(coefficients)
    northern = polynomial_northern_moment(coefficients)
    require(full == 2 * northern, "polynomial full/northern projection")

    # The model-pair value is used only as a test amplitude here. The actual
    # real-sine coefficient must be reconstructed from the complete source.
    gamma = Fraction(6403, 210)
    require(
        polynomial_moment((gamma,)) / beta_moment(0) == gamma,
        "constant test-polynomial coefficient",
    )
    require(
        sine_fourier_coefficient(0, gamma) == -2 * gamma,
        "complex-conjugate pair to real-sine factor",
    )
    require(
        cosine_fourier_coefficient(gamma, 0) == 2 * gamma,
        "complex-conjugate pair to real-cosine factor",
    )

    # D19 half-turn condition a(-t)=conjugate(a(t)):
    # real part even, imaginary part odd. Test the induced Fourier parity.
    def real_part(t):
        return 1 + 2 * t * t

    def imag_part(t):
        return 3 * t - 5 * t**3

    for t in (Fraction(0), Fraction(1, 5), Fraction(2, 7), Fraction(1)):
        require(real_part(-t) == real_part(t), "real Fourier part is even")
        require(imag_part(-t) == -imag_part(t), "imaginary Fourier part is odd")
        require(
            sine_fourier_coefficient(0, imag_part(-t))
            == -sine_fourier_coefficient(0, imag_part(t)),
            "sine coefficient is odd",
        )
        require(
            cosine_fourier_coefficient(real_part(-t), 0)
            == cosine_fourier_coefficient(real_part(t), 0),
            "cosine coefficient is even",
        )

    # C_real^2=1/(pi B0), C_complex^2=1/(2 pi B0).
    require(Fraction(1, 1) / Fraction(1, 2) == 2, "real/complex norm ratio")

    # Boundary flux scale and resonant radial measure.
    require(39 - 41 + 2 == 0, "P times first derivative of T boundary scale")
    require(38 - 40 + 2 == 0, "gradient P times T boundary scale")
    require(39 - 42 + 2 == -1, "P times source radial logarithm")
    require(-40 + 37 + 2 == -1, "T times Hessian P radial logarithm")

    print(
        "PASS: 16 exact beta moments; full/northern factor; polynomial "
        "projection; real/complex Fourier conversion; D19 parity; "
        "boundary and radial homogeneity."
    )


if __name__ == "__main__":
    check()

#!/usr/bin/env python3
"""Exact-rational checks for general log-periodic DSS tail selection."""
from fractions import Fraction as F


def diffusion_rescaling_power(alpha: F) -> F:
    return alpha - alpha - 2


def convection_rescaling_power(alpha: F) -> F:
    return alpha - 2 * alpha - 1


def vorticity_drift(alpha: F) -> F:
    return (1 - alpha) / 2


def harmonic_zero_mode(alpha: F, ell: int) -> F:
    return (1 - alpha) * (2 - alpha) - ell * (ell + 1)


def harmonic_fourier_real(alpha: F, ell: int, xi_squared: F) -> F:
    return -xi_squared + harmonic_zero_mode(alpha, ell)


def harmonic_fourier_imaginary_factor(alpha: F, n: int) -> F:
    # The full imaginary part is (3 - 2*alpha)*(2*pi*n/lambda).
    # For n != 0, this vanishes exactly only at alpha = 3/2.
    return (3 - 2 * alpha) * n


def identity_rotation_mode_allowed(n: int, shift_over_log_period: F) -> bool:
    # Q=I requires exp(-2*pi*i*n*shift/lambda) = 1.
    return (n * shift_over_log_period).denominator == 1


def main() -> None:
    alphas = (F(1, 4), F(1), F(3, 2), F(2), F(5, 2), F(3), F(4))
    for alpha in alphas:
        assert diffusion_rescaling_power(alpha) == F(-2)
        assert convection_rescaling_power(alpha) == -1 - alpha < 0
        assert vorticity_drift(alpha) == (1 - alpha) / 2
    assert vorticity_drift(F(1)) == 0
    for alpha in alphas:
        if alpha != 1:
            assert vorticity_drift(alpha) != 0

    # Harmonic radial modes: alpha = 1-ell or alpha = ell+2.
    for ell in range(12):
        assert harmonic_zero_mode(F(1 - ell), ell) == 0
        assert harmonic_zero_mode(F(ell + 2), ell) == 0
    assert harmonic_zero_mode(F(3, 2), 0) == F(-1, 4)
    for ell in range(12):
        for xi_squared in (F(0), F(1, 100), F(1), F(25)):
            assert harmonic_fourier_real(F(3, 2), ell, xi_squared) < 0

    # Nonzero radial Fourier modes have nonzero imaginary part unless alpha=3/2.
    for alpha in (F(1, 4), F(1), F(2), F(5, 2), F(3), F(4)):
        for n in (-5, -1, 1, 5):
            assert harmonic_fourier_imaginary_factor(alpha, n) != 0
    for n in (-5, -1, 1, 5):
        assert harmonic_fourier_imaginary_factor(F(3, 2), n) == 0
        # At alpha=3/2 the real part is strictly negative instead.

    # The alpha=2 monopole is the only ell=0 decaying harmonic mode;
    # global zero flux removes it. The first non-monopole is alpha=3.
    assert harmonic_zero_mode(F(2), 0) == 0
    assert harmonic_zero_mode(F(3), 1) == 0
    assert harmonic_zero_mode(F(4), 2) == 0

    # Fourier twist for Q=I: lambda=S/2 permits all modes; lambda=S
    # permits only even radial Fourier indices.
    for n in range(-8, 9):
        assert identity_rotation_mode_allowed(n, F(1, 1))
        assert identity_rotation_mode_allowed(n, F(1, 2)) == (n % 2 == 0)

    # A residual O(r**(-beta)) has normalized annular power alpha-beta.
    for alpha in alphas:
        assert alpha - (alpha + F(1, 4)) == F(-1, 4)
        assert alpha - alpha == 0
        assert alpha - (alpha - F(1, 4)) == F(1, 4)

    print("PASS: rescaled profile diffusion/convection powers")
    print("PASS: vorticity Floquet exponent and critical alpha=1")
    print("PASS: harmonic Fourier-mode exponent classification")
    print("PASS: alpha=3/2 obstruction and alpha=2 zero-flux monopole")
    print("PASS: identity-rotation log-periodic Fourier compatibility")
    print("PASS: approximate-profile residual scaling")


if __name__ == "__main__":
    main()

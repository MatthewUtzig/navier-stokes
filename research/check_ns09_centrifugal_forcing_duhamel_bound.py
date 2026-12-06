#!/usr/bin/env python3
"""Exact-rational algebra checks for the NS-09 centrifugal Duhamel estimate.

This checks exponent bookkeeping, Navier--Stokes scaling, and the time-kernel
concentration obstruction. It does not prove Sobolev/HLS or simulate NS.
"""
from fractions import Fraction as F


def check_interpolation_and_hls():
    # L2--L6 interpolation at L4.
    assert F(1, 4) == F(1, 4) * F(1, 2) + F(3, 4) * F(1, 6)
    # I_{1/2}: L^{4/3}(R) -> L^4(R).
    assert F(1, 4) == F(3, 4) - F(1, 2)
    # (||grad W||_2^{3/2})^{4/3} = ||grad W||_2^2.
    assert F(3, 2) * F(4, 3) == 2
    # Energy powers combine to E_0^1.
    assert F(1, 4) + F(3, 4) == 1


def check_navier_stokes_scaling():
    # u_lambda(x,t)=lambda*u(lambda*x,lambda^2*t).
    # L4_t L2_x scales lambda^(1 - 3/2 - 2/4) = lambda^-1.
    response_exponent = F(1) - F(3, 2) - F(2, 4)
    # E_0 = 1/2 ||u_0||_2^2 scales lambda^(2-3)=lambda^-1.
    energy_exponent = F(2) - F(3)
    assert response_exponent == energy_exponent == -1


def check_no_l_infinity_upgrade():
    # epsilon=N^-4, g_N=N^3 1_[T-epsilon,T].
    # Integral |g_N|^(4/3) ds = N^4 * N^-4 = 1, so ||g_N||_(4/3)=1.
    # Integral_0^epsilon tau^-1/2 d tau = 2 sqrt(epsilon)=2/N^2.
    # Thus the terminal fractional integral is N^3*(2/N^2)=2N.
    for n in (1, 2, 3, 4, 8, 16, 32, 64, 128):
        epsilon = F(1, n**4)
        amplitude = n**3
        l43_power_integral = epsilon * n**4
        terminal_value = F(amplitude) * 2 * F(1, n**2)
        assert l43_power_integral == 1
        assert terminal_value == 2 * n
    assert terminal_value > 0


def main():
    check_interpolation_and_hls()
    check_navier_stokes_scaling()
    check_no_l_infinity_upgrade()
    print("PASS: L2-L6 interpolation and time-HLS exponents")
    print("PASS: energy power and Navier-Stokes scaling bookkeeping")
    print("PASS: exact L^(4/3)-unit sequence with terminal I_(1/2) value 2N")
    print("LIMIT: algebraic regression only; no Sobolev/HLS proof or NS trajectory")


if __name__ == "__main__":
    main()

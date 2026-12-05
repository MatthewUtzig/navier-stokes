#!/usr/bin/env python3
"""Exact-rational regressions for the log-periodic pressure multiplier."""
from fractions import Fraction as F


def multiplier_ratio_squared(omega_squared):
    """Square of the pressure multiplier relative to 1/(4 pi)."""
    x = F(omega_squared)
    if x < 0:
        raise ValueError("frequency squared must be nonnegative")
    return F(9, 9 + x)


def check_nonzero_fourier_multiplier():
    # The n-th nonzero Fourier mode has omega_n^2=n^2 omega_1^2.
    for fundamental_squared in (
        F(1, 100), F(1, 16), F(1, 4), F(1), F(4), F(25), F(100)
    ):
        first = multiplier_ratio_squared(fundamental_squared)
        assert first <= 1
        for n in range(2, 20):
            mode = multiplier_ratio_squared(n*n*fundamental_squared)
            assert mode <= first


def check_manufactured_example_norm_ratio():
    # For x=omega^2, remove the common pi/omega factors from
    # ||p-pbar||^2 and ||H-Hbar||^2 in the worked example.
    for x in (F(1, 100), F(1, 16), F(1, 4), F(1), F(4), F(25), F(100)):
        p_coefficient = (x + 1) * (x + 25) / (100 * (4*x + 9))
        h_coefficient = 4 * (x + 1) * (x + 25) / 225
        scaled_ratio = 16 * p_coefficient / h_coefficient
        exact_ratio = F(9, 9 + 4*x)
        fundamental_bound = F(9, 9 + x)
        assert scaled_ratio == exact_ratio
        assert scaled_ratio <= fundamental_bound


def main():
    check_nonzero_fourier_multiplier()
    check_manufactured_example_norm_ratio()
    print("PASS: nonzero Fourier pressure multiplier is maximized at |n|=1")
    print("PASS: manufactured log-periodic norm ratio matches its exact multiplier")
    print("SCOPE: algebraic regression only; no PDE theorem is verified")


if __name__ == "__main__":
    main()

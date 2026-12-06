#!/usr/bin/env python3
"""Exact-rational scaling audit for the 5D endpoint Duhamel map."""
from fractions import Fraction as F


def heat_derivative_exponent(d: int, p: F, q: F) -> F:
    return F(1, 2) + F(d, 2) * (F(1, 1) / p - F(1, 1) / q)


def main():
    gamma = heat_derivative_exponent(5, F(5, 2), F(5, 1))
    assert gamma == 1
    # The time kernel tau^{-gamma} is locally integrable iff gamma < 1.
    assert gamma >= 1
    # Nearby target exponents distinguish subcritical smoothing from endpoint.
    assert heat_derivative_exponent(5, F(5, 2), F(4, 1)) == F(7, 8)
    assert heat_derivative_exponent(5, F(5, 2), F(6, 1)) == F(13, 12)
    print("PASS: d=5, p=5/2 -> q=5 gives exact endpoint exponent gamma=1")
    print("PASS: q=4 is time-integrable; q=6 is more singular than the endpoint")
    print("CONCLUSION: absolute Duhamel integration at q=5 has a logarithmic time divergence")


if __name__ == "__main__":
    main()

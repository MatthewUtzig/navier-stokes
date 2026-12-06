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
    gamma_sub = heat_derivative_exponent(5, F(5, 2), F(4, 1))
    gamma_super = heat_derivative_exponent(5, F(5, 2), F(6, 1))
    assert gamma_sub == F(7, 8)
    assert gamma_super == F(13, 12)

    # For K(tau)=tau^{-gamma}, the ratio of consecutive dyadic-shell
    # integrals is 2**(gamma-1). At gamma=1 each shell contributes
    # exactly log(2), hence N shells contribute N*log(2).
    assert gamma == 1
    assert F(2) ** (gamma - 1) == 1
    assert F(2) ** (gamma_sub - 1) < 1
    assert F(2) ** (gamma_super - 1) > 1

    # A temporal gain tau**alpha changes the kernel exponent to gamma-alpha.
    alpha = F(1, 8)
    assert gamma - alpha == F(7, 8) < 1
    assert gamma - F(0) == 1  # no gain: endpoint remains non-integrable

    # General d-dimensional criterion: gamma < 1 iff 1/p - 1/q < 1/d.
    # The scale-matched pair p=d/2, q=d is exactly critical in every d.
    for d in range(2, 10):
        p = F(d, 2)
        q_endpoint = F(d, 1)
        q_subcritical = F(2 * d, 3)
        q_supercritical = F(2 * d, 1)
        assert heat_derivative_exponent(d, p, q_endpoint) == 1
        assert heat_derivative_exponent(d, p, q_subcritical) == F(3, 4)
        assert heat_derivative_exponent(d, p, q_supercritical) == F(5, 4)

    print("PASS: d=5, p=5/2 -> q=5 gives exact endpoint exponent gamma=1")
    print("PASS: dyadic shell contributions are scale-invariant at gamma=1")
    print("PASS: q=4 shells decay; q=6 shells grow toward the singular endpoint")
    print("PASS: any positive temporal power gain makes this endpoint kernel integrable")
    print("CONCLUSION: uniform source control alone cannot close absolute Duhamel integration")


if __name__ == "__main__":
    main()

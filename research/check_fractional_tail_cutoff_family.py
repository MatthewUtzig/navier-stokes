#!/usr/bin/env python3
"""Exact-rational checks for the cutoff flux identity at rational exponents.

For 0 < alpha < 1 and K=(rho*chi(rho)^2)', integration by parts gives
  integral_0^1 rho**(-alpha) K(rho) d rho
    = alpha * integral_0^1 rho**(-alpha) chi(rho)^2 d rho.
For alpha=p/q, substitute rho=x**q to reduce both sides to exact
polynomial integrals over [0,1]. This checks several distinct exponents
without floating-point quadrature.
"""
from fractions import Fraction as F


def trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def add(left, right):
    out = [F(0)] * max(len(left), len(right))
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i] += value
    return trim(out)


def multiply(left, right):
    out = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return trim(out)


def derivative(poly):
    return trim([F(i) * poly[i] for i in range(1, len(poly))] or [F(0)])


def compose_power(poly, exponent):
    out = [F(0)] * ((len(poly) - 1) * exponent + 1)
    for i, coefficient in enumerate(poly):
        out[i * exponent] = coefficient
    return trim(out)


def integrate_unit_interval(poly):
    return sum((coefficient / F(i + 1)
                for i, coefficient in enumerate(poly)), F(0))


def weighted_integral(poly, alpha):
    """Exact integral of rho**(-alpha)*poly(rho), alpha=p/q in (0,1)."""
    p, q = alpha.numerator, alpha.denominator
    transformed = compose_power(poly, q)
    # rho=x**q: rho**(-p/q) d rho = q*x**(q-p-1) dx.
    shifted = [F(0)] * (q - p - 1) + transformed
    return F(q) * integrate_unit_interval(shifted)


def cutoff_polynomials():
    # C^2 quintic transition: chi(0)=1, chi(1)=0 and
    # chi'(0)=chi'(1)=chi''(0)=chi''(1)=0.
    chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
    chi_squared = multiply(chi, chi)
    flux = add(chi_squared, [F(0)] + derivative(chi_squared))
    return chi, chi_squared, flux


def check_exponent(alpha):
    assert F(0) < alpha < F(1)
    _, chi_squared, flux = cutoff_polynomials()
    lhs = weighted_integral(flux, alpha)
    rhs = alpha * weighted_integral(chi_squared, alpha)
    assert lhs == rhs
    assert lhs > 0
    return lhs


def main():
    exponents = (F(1, 4), F(1, 3), F(1, 2), F(2, 3), F(3, 4), F(4, 5))
    for alpha in exponents:
        value = check_exponent(alpha)
        print(f"alpha={alpha}: exact positive coefficient {value}")
    print(f"verified {len(exponents)} rational exponents exactly")


if __name__ == "__main__":
    main()

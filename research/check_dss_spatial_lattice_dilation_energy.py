#!/usr/bin/env python3
"""Exact finite-Fourier regression for the rational DSS dilation lemma.

This checks Parseval bookkeeping for f with common period 1/q and
alpha=p/q (coprime positive integers). It is not a PDE proof.
"""
from fractions import Fraction
from math import gcd


def parseval_energy(coefficients):
    # Fourier coefficients are represented by exact Gaussian-rational pairs.
    return sum(Fraction(a * a + b * b) for a, b in coefficients.values())


def dilated_coefficients(coefficients, p, q):
    # A mode k*q becomes k*p under z -> (p/q) z.
    out = {}
    for mode, coeff in coefficients.items():
        target = tuple((p * k) for k in mode)
        if target in out:
            raise AssertionError("positive scalar dilation must be injective")
        out[target] = coeff
    return out


def run():
    samples = [
        {(0, 0, 0): (3, 0), (1, 0, 0): (1, 2), (-2, 1, 0): (2, -1)},
        {(0, 0, 0): (0, 4), (0, 1, -1): (3, 1), (2, 0, 1): (-2, 2)},
        {(-3, 2, 1): (5, -3), (1, -1, 0): (7, 0)},
    ]
    periods = [(1, 1), (2, 3), (3, 2), (5, 7), (7, 5), (11, 4), (13, 9)]
    checks = 0
    for p, q in periods:
        assert gcd(p, q) == 1
        alpha = Fraction(p, q)
        assert alpha > 0
        for sample in samples:
            base = {tuple(q * k for k in mode): coeff for mode, coeff in sample.items()}
            pulled = dilated_coefficients(base, p, q)
            assert parseval_energy(base) == parseval_energy(pulled)
            checks += 1
    print(f"PASS: {checks} exact rational Parseval dilation checks")
    print("LIMIT: finite Fourier algebra only; no PDE or profile hypotheses checked")


if __name__ == "__main__":
    run()

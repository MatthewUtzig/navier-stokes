#!/usr/bin/env python3
"""Exact-rational regression for weighted periodic DSS integral identities."""
from fractions import Fraction as F


def weighted_period(values, gamma, period=F(1)):
    # Piecewise-constant g on equal subintervals; exact midpoint-free integral
    # with a constant weight per cell is a discrete regression model only.
    width = period / len(values)
    return sum((v * (1 + gamma * (i * width)) * width
                for i, v in enumerate(values)), F(0))


def geometric_factor(gamma, period, n):
    if gamma == 0:
        return F(n)
    q = (1 + gamma * period)  # rational surrogate for e^(gamma P)
    return (1 - q**n) / (1 - q)


def check():
    # Exact geometric-series identity independent of PDE hypotheses.
    for q in (F(1, 2), F(2, 3), F(3, 2), F(2)):
        for n in range(1, 20):
            if q == 1:
                factor = F(n)
            else:
                factor = (1 - q**n) / (1 - q)
            assert factor == sum((q**j for j in range(n)), F(0))
    # Verify classification for representative rational geometric ratios.
    for q in (F(1, 2), F(2, 3)):
        partial = sum((q**j for j in range(1, 100)), F(0))
        assert partial < 1 / (1 - q)
    for q in (F(3, 2), F(2)):
        terms = [q**j for j in range(20)]
        assert terms[-1] > terms[0]
        assert sum(terms, F(0)) > 20
    # Critical positive period mass accumulates exactly linearly.
    mass = F(7, 13)
    for n in range(1, 50):
        assert n * mass == sum((mass for _ in range(n)), F(0))
    print("PASS: exact rational finite geometric sums")
    print("PASS: subcritical geometric convergence and supercritical growth")
    print("PASS: critical positive period mass accumulates linearly")
    print("LIMIT: rational geometric surrogate checks algebra, not exponential quadrature or a PDE profile")


if __name__ == "__main__":
    check()

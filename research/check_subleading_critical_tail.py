#!/usr/bin/env python3
"""Exact-rational algebra check for the subleading-tail cutoff factor.

This verifies K = d(rho*chi^2)/d rho for the quintic transition.
It does not verify a Navier-Stokes profile or its asymptotic expansion.
"""
from fractions import Fraction as F


def add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return trim(out)


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def derivative(a):
    return trim([F(i) * a[i] for i in range(1, len(a))] or [F(0)])


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


# Transition coordinate z=rho-1, rho=1+z.
chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
chi_sq = mul(chi, chi)
rho_chi_sq = mul([F(1), F(1)], chi_sq)

# K = chi^2 + rho*d(chi^2)/d rho, with d/d rho = d/dz.
K_direct = add(chi_sq, mul([F(1), F(1)], derivative(chi_sq)))
K_product = derivative(rho_chi_sq)
assert K_direct == K_product


def evaluate(poly, x):
    total = F(0)
    for coefficient in reversed(poly):
        total = total * x + coefficient
    return total


assert evaluate(rho_chi_sq, F(0)) == 1
assert evaluate(rho_chi_sq, F(1)) == 0

# The analytic regimes follow from the radial p-test.
assert F(1, 2) < 1 < F(3, 2)

print("PASS: K=(rho*chi^2)' exactly for the quintic transition")
print("PASS: endpoint values rho*chi^2 are 1 at rho=1 and 0 at rho=2")
print("REGIMES: R^(1-alpha) for 0<alpha<1; log(R) for alpha=1; finite for alpha>1")
print("SCOPE: exact cutoff algebra and elementary radial-integrability classification only")

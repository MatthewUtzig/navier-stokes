#!/usr/bin/env python3
"""Exact-rational checker for the critical logarithmic cutoff finite part."""
from fractions import Fraction as F


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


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


def derivative(p):
    return trim([F(i) * p[i] for i in range(1, len(p))] or [F(0)])


def evaluate(p, x):
    value = F(0)
    for coefficient in reversed(p):
        value = value * x + coefficient
    return value


# z=rho-1; quintic smoothstep transition on 0<=z<=1.
chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
chi2 = mul(chi, chi)
rho_chi2 = mul([F(1), F(1)], chi2)
K_direct = add(chi2, mul([F(1), F(1)], derivative(chi2)))
K_product = derivative(rho_chi2)
assert K_direct == K_product
assert evaluate(chi, F(0)) == 1 and evaluate(chi, F(1)) == 0

# Divide chi(z)^2 by 1+z: chi^2=(1+z)q+r.
n = len(chi2) - 1
q = [F(0)] * n
q[-1] = chi2[-1]
for k in range(n - 1, 0, -1):
    q[k - 1] = chi2[k] - q[k]
remainder = chi2[0] - q[0]
assert all(chi2[k] == q[k] + q[k - 1] for k in range(1, n))
assert chi2[n] == q[n - 1]
assert remainder == 1024

# Integral_0^1 q(z) dz + remainder*log(2).
rational_part = sum(c / F(i + 1) for i, c in enumerate(q))
assert rational_part == F(-17027, 24)
assert -1 + rational_part == F(-17051, 24)

print("PASS: K=(rho*chi^2)' exactly")
print("PASS: quintic transition endpoints")
print("PASS: integral_1^2 chi^2/rho = 1024*log(2) - 17027/24")
print("PASS: cutoff finite part excluding -log(r0) = 1024*log(2) - 17051/24")
print("SCOPE: exact cutoff algebra only; profile asymptotics remain conditional")

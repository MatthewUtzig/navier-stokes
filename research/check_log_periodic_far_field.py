#!/usr/bin/env python3
"""Regression checks for log-periodic far-field averaging identities.

These checks verify cutoff/Fourier algebra only; they do not verify a PDE profile.
"""
from cmath import exp
from fractions import Fraction as F
from math import pi


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def derivative(a):
    return [F(i) * a[i] for i in range(1, len(a))] or [F(0)]


def integrate(a, left=F(0), right=F(1)):
    return sum((c * (right ** (i + 1) - left ** (i + 1)) / F(i + 1)
                for i, c in enumerate(a)), F(0))


def evaluate(a, x):
    total = F(0)
    for c in reversed(a):
        total = total * x + c
    return total


# Quintic transition chi(1+z)=1-10z^3+15z^4-6z^5.
chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
chi_sq = mul(chi, chi)
rho_chi_sq = mul([F(1), F(1)], chi_sq)
h_transition = derivative(rho_chi_sq)

# On rho in [0,1], h=1. On [1,2], h=d(rho*chi^2)/d rho.
assert evaluate(chi, F(0)) == 1 and evaluate(chi, F(1)) == 0
assert integrate(h_transition) == evaluate(rho_chi_sq, F(1)) - evaluate(rho_chi_sq, F(0)) == -1
integral_h = F(1) + integrate(h_transition)
assert integral_h == 0, integral_h

# DSS period P in s induces period P/2 in log-radius.
# Every nonzero Fourier mode of M(log R - s/2 + log rho) averages to zero
# over one s-period; the zero mode is killed by integral(h)=0.
P = 1.7
for n in range(-8, 9):
    if n == 0:
        time_average = 1.0 + 0.0j
    else:
        omega = 4.0 * pi * n / P
        time_average = (2.0 / (-1j * omega * P)) * (exp(-1j * omega * P / 2.0) - 1.0)
        assert abs(time_average) < 2e-12, (n, time_average)
assert integral_h == 0

print("PASS: quintic cutoff has exact zero mean integral(h)=0")
print("PASS: all nonzero DSS-compatible Fourier modes average to zero over one s-period")
print("PASS: the zero Fourier mode is removed by integral(h)=0")
leading_velocity_power = -1
remainder_velocity_power = -3
radial_energy_remainder_power = 2 + leading_velocity_power + remainder_velocity_power
assert radial_energy_remainder_power == -2 and radial_energy_remainder_power < -1
print("PASS: O(r^-3) velocity remainder gives an integrable O(r^-2) radial energy remainder")
print("SCOPE: cutoff and Fourier identities only; no profile existence or blow-up claim")

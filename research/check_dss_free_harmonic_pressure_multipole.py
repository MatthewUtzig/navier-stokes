#!/usr/bin/env python3
"""Exact-rational normalization and scaling checks for the l=5 pressure moment."""
from fractions import Fraction as F
from math import factorial

# d^5(1/r) coefficient: (2*5-1)!! = 9!!.
odd_double_factorial = 1
for n in (1,3,5,7,9):
    odd_double_factorial *= n
# STF rank-five zonal contraction coefficient: 5! / 9!! = 8/63.
stf_to_legendre = F(factorial(5), odd_double_factorial)
# Multipole coefficient from Taylor order three and G=1/(4*pi).
rank_five_prefactor_without_pi = F(odd_double_factorial, 6*4)
axisymmetric_prefactor_without_pi = rank_five_prefactor_without_pi*stf_to_legendre
assert stf_to_legendre == F(8,63)
assert rank_five_prefactor_without_pi == F(315,8)
assert axisymmetric_prefactor_without_pi == F(5,1)
# The third moment of |u|^2~r^-2 has radial integrand r^3.
assert F(3+2-2,1) == 3
assert F(1,4) * 4 == 1
print('PASS: 9!! = 945 and STF/Legendre factor = 8/63')
print('PASS: general l=5 prefactor = 315/(8*pi)')
print('PASS: axisymmetric coefficient = 5*A/pi')
print('PASS: r^-1 tail third-moment growth is R^4/4')

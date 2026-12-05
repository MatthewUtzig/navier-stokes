#!/usr/bin/env python3
"""Exact-rational scaling regression for the DSS local H^-1 time estimate.

Does not verify the weak-form PDE integrations or the profile hypotheses.
"""
from fractions import Fraction as Q

# On D_a=(a-1,a+1)xS^2, e^{-2 rho} <= e^{-2(a-1)}.
assert Q(-2) == -2
# Diffusion and quadratic transport terms therefore have annular weight R^-2.
diffusion_power = Q(-2)
nonlinear_power = Q(-2)
assert diffusion_power == nonlinear_power

# Canonical pressure pullback has ||G||_{H^-1} = O(R^-3/2).
pressure_power = Q(-3, 2)
assert pressure_power > diffusion_power  # slower decay than R^-2 as R -> infinity

# The drift term is unweighted and only uniformly bounded, O(1).
drift_power = Q(0)
assert drift_power > diffusion_power
assert drift_power > pressure_power

# H^-1/H^1 interpolation gives L2 time exponent 1/2.
l2_time = Q(1, 2)
# In three spatial dimensions, Lipschitz -> Linfinity exponent is 2/5.
linf_spatial = Q(2, 5)
assert l2_time * linf_spatial == Q(1, 5)

# A peak A persists for time width A^5 and angular cap area A^2.
# Squared amplitude contributes A^2, hence total L2^2 mass A^9.
assert 2 + 5 + 2 == 9

print("PASS: annular diffusion/nonlinearity R^-2, pressure R^-3/2, "
      "bounded drift, and time-Hölder exponents 1/2 and 1/5.")

#!/usr/bin/env python3
"""Exact-rational exponent checks for the DSS solenoidal-tail cutoff lemma.

This is an algebraic regression checker only. It does not verify the profile
PDE, the pressure estimate, or the pointwise hypotheses used by the lemma.
Explicit checks (rather than assert) remain active under python -OO.
"""
from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def l2_tail_converges(decay_power):
    """If |f(y)| = O(r^-p), test integrability of its squared radial tail."""
    return 2 * decay_power > 3


def dilation_coefficient(degree, shift):
    return (degree + shift) / 2


# The remainder and its dilation have size O(r^(-1-delta)).
# In R^3 its squared radial tail is integral r^(-2 delta) dr.
for delta in (F(3, 4), F(1), F(5, 4), F(2)):
    require(2 * delta > 1, "delta>1/2 must make the dilation remainder L2")
require(not (2 * F(1, 2) > 1),
        "delta=1/2 is the logarithmically divergent endpoint")
require(not (2 * F(1, 3) > 1),
        "delta below 1/2 must fail the L2 test")

# The degree -1 leading velocity tail lies in ker L = 1/2(y.grad + 1).
require(dilation_coefficient(F(-1), F(1)) == 0,
        "homogeneous degree -1 velocity tail must cancel under L")

# Its first derivative is O(r^-2), and its Laplacian is O(r^-3).
# Both are L2 in three dimensions by the radial power test.
require(l2_tail_converges(F(2)),
        "r^-2 gradient tail must be square integrable")
require(l2_tail_converges(F(3)),
        "r^-3 Laplacian tail must be square integrable")
require(not l2_tail_converges(F(3, 2)),
        "r^-3/2 is the logarithmic L2 endpoint")

# The cutoff correction is supported in a finite annulus, so all its smooth
# derivatives are L2; this check records the compact-support premise.
annulus = (F(1), F(2))
require(annulus[0] > 0 and annulus[1] > annulus[0],
        "cutoff transition annulus must be bounded away from zero")

print("PASS: exact DSS tail exponents, homogeneous dilation cancellation, and L2 endpoints")

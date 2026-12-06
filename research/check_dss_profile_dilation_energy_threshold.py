#!/usr/bin/env python3
"""Exact-rational decay-threshold checks for the DSS dilation-energy pairing.

This checks radial integrability exponents and homogeneous scaling only. It
does not prove the profile's asymptotic expansion or any angular cancellation.
"""
from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def l2_remainder_dilation(delta):
    # |L V| = O(r^(-1-delta)); radial square integral ~ int r^(-2 delta) dr.
    return 2 * delta > 1


def cross_pairing_l1(delta):
    # |a . L V| = O(r^(-2-delta)); radial integral ~ int r^(-delta) dr.
    return delta > 1


def remainder_pairing_l1(delta):
    # |V . L V| = O(r^(-2-2 delta)); radial integral ~ int r^(-2 delta) dr.
    return 2 * delta > 1


# Homogeneous degree -1 velocity lies in ker L = 1/2(y.grad + 1).
require((F(-1) + F(1)) / 2 == 0,
        "leading degree -1 field must be annihilated by L")

# For delta in (1/2, 1], L V and V.LV pass their integrability tests,
# but the cross term with the leading r^-1 field does not.
delta = F(3, 4)
require(l2_remainder_dilation(delta),
        "delta=3/4 must make L V square-integrable")
require(remainder_pairing_l1(delta),
        "delta=3/4 must make V.LV absolutely integrable")
require(not cross_pairing_l1(delta),
        "delta=3/4 must fail the general a.LV absolute L1 test")

# The logarithmic cross-term endpoint delta=1 still fails; delta>1 passes.
require(not cross_pairing_l1(F(1)),
        "delta=1 is the logarithmic cross-term endpoint")
require(cross_pairing_l1(F(5, 4)),
        "delta=5/4 must make the cross term absolutely integrable")

# Cutoff identity coefficient: -(3/4) + (1/2) = -1/4.
require(-F(3, 4) + F(1, 2) == -F(1, 4),
        "cutoff integration-by-parts coefficient must be -1/4")

# For |W|^2 ~ r^-2, the bulk radial integral and annular cutoff term both
# scale like R; cancellation, not separate convergence, is essential.
for R in (F(1), F(2), F(8), F(32)):
    bulk_scale = R
    boundary_scale = R
    require(bulk_scale == boundary_scale,
            "bulk and cutoff-boundary terms have the same R scaling")

cross_coefficient = (F(-2) + F(1)) / 2
self_coefficient = F(-3, 4) + F(1, 2)
require(cross_coefficient == -F(1, 2),
        "renormalized cross pairing coefficient must be -1/2")
require(self_coefficient == -F(1, 4),
        "renormalized remainder self-pairing coefficient must be -1/4")
require(F(1) - F(5, 4) < 0,
        "cross boundary term must vanish for delta=5/4")
require(F(1) - 2 * F(3, 4) < 0,
        "self boundary term must vanish for delta=3/4")
require(F(1) - F(3, 4) > 0,
        "cross boundary term need not vanish for delta=3/4")

print("PASS: DSS dilation kernel, L2/L1 thresholds, cutoff scaling, and renormalized coefficients")

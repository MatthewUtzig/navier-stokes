#!/usr/bin/env python3
"""Exact-rational regression checks for the Hilbert-tail bridge constants.

This checks algebraic constants, the interval-overlap bound, the DSS dilation
homogeneity cancellation, and the L2 threshold for the cutoff remainder.
It is a regression checker, not a proof of the functional-analytic theorem.
"""
from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def modulus_squared(K, M, h):
    # (2 K sqrt(2 K M) sqrt(h))^2
    return 8 * K**3 * M * h


def choose_delta(K, M, P, eps):
    require(K >= 0 and M >= 0 and P > 0 and eps > 0,
            "invalid Hilbert-bridge parameters")
    c = 8 * K**3 * M
    if c == 0:
        return P / 2
    return min(P / 2, eps**2 / (4 * c))


def overlap_length(P, t0, delta):
    return min(P, t0 + delta) - max(F(0), t0 - delta)


def dilation_coefficient(homogeneous_degree, shift):
    # Generator 1/2 (y . grad + shift) on a homogeneous field.
    return (homogeneous_degree + shift) / 2


# Check the exact interpolation/modulus constants and endpoint-safe interval.
cases = [
    (F(1), F(1), F(2), F(1)),
    (F(2), F(3), F(1), F(1, 2)),
    (F(0), F(7), F(3), F(1, 3)),
    (F(3, 2), F(0), F(2), F(1, 2)),
    (F(1, 2), F(5, 4), F(4), F(3, 5)),
]
for K, M, P, eps in cases:
    delta = choose_delta(K, M, P, eps)
    require(delta > 0, "chosen time radius must be positive")
    require(delta <= P / 2, "time radius must not exceed half-period")
    require(modulus_squared(K, M, delta) <= eps**2 / 4,
            "modulus must be at most eps/2")
    for t0 in (F(0), delta / 2, P / 2, P - delta / 2, P):
        require(overlap_length(P, t0, delta) >= delta,
                "clipped interval must have measure at least delta")

# Negative control: doubling a radius chosen at the active modulus threshold
# violates the required eps/2 modulus bound.
K, M, P, eps = F(1), F(1), F(2), F(1)
good = choose_delta(K, M, P, eps)
bad = 2 * good
require(good == F(1, 32), "unexpected exact threshold radius")
require(modulus_squared(K, M, bad) > eps**2 / 4,
        "negative control should violate the modulus bound")

# For |V| + r|grad V| = O(r^(-1-delta)), L V has the same tail.
# Its radial L2 integral is comparable to integral_1^infty r^(-2 delta) dr.
require(2 * F(3, 4) > 1, "delta=3/4 must give an L2 tail")
require(not (2 * F(1, 2) > 1), "delta=1/2 is the logarithmic endpoint")

# The leading homogeneous velocity tail is in ker L; its curl has degree -2
# and is in ker curl(L .) = 1/2(y.grad + 2) on vorticity.
require(dilation_coefficient(F(-1), F(1)) == 0,
        "degree -1 velocity tail must cancel under L")
require(dilation_coefficient(F(-2), F(2)) == 0,
        "degree -2 vorticity tail must cancel under curl(L .)")

# Finite-dimensional exact-rational regression for the compact-image lemma.
# The net vectors have zero tail beyond R; nearby vectors inherit a small tail
# because coordinate tail projection is an orthogonal contraction.
def norm_squared(vector):
    return sum((x * x for x in vector), F(0))


def tail_norm_squared(vector, R):
    return sum((x * x for i, x in enumerate(vector) if i >= R), F(0))


eps = F(1, 2)
R = 3
net = [
    (F(1), F(0), F(2), F(0), F(0), F(0)),
    (F(0), F(1, 3), F(-1), F(0), F(0), F(0)),
    (F(2, 5), F(-2, 5), F(0), F(0), F(0), F(0)),
]
for f in net:
    require(tail_norm_squared(f, R) == 0,
            "finite-net centers must have zero projected tail")

nearby = [
    (net[0][0], net[0][1], net[0][2], F(1, 3), F(0), F(0)),
    (net[1][0], net[1][1], net[1][2], F(0), F(1, 4), F(0)),
    (net[2][0], net[2][1], net[2][2], F(0), F(0), F(1, 5)),
]
for center, f in zip(net, nearby):
    difference = tuple(a - b for a, b in zip(f, center))
    require(norm_squared(difference) <= eps**2,
            "sample must lie within the finite-net radius")
    require(tail_norm_squared(f, R) <= eps**2,
            "contractive tail projection must preserve the net error bound")

# Negative control: a sample outside the net radius need not have a small tail.
bad_difference = (F(0), F(0), F(0), F(2, 3), F(0), F(0))
require(norm_squared(bad_difference) > eps**2,
        "negative control must lie outside the net radius")

print("PASS: Hilbert-tail constants, compact-net contraction, DSS dilation, and delta>1/2 threshold")

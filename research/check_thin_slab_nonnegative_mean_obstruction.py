#!/usr/bin/env python3
"""Exact-rational sanity checks for the nonnegative-mean thin-slab corollary."""
from fractions import Fraction as Q

# Piecewise-constant nonnegative axial profiles on equal-width cells.
profiles = (
    (Q(1), Q(0), Q(2), Q(1, 3)),
    (Q(1, 5), Q(2, 5), Q(3, 5)),
    (Q(0), Q(0), Q(0), Q(0)),
)
for h in profiles:
    assert all(x >= 0 for x in h)
    mean = sum(h, Q(0))
    if any(x > 0 for x in h):
        assert mean > 0
    else:
        assert mean == 0

# A sign-changing profile can have zero mean, but it is not nonnegative.
sign_changing = (Q(1), Q(-1), Q(0))
assert sum(sign_changing, Q(0)) == 0
assert not all(x >= 0 for x in sign_changing)

# For nonzero A and nonnegative nonzero H, the sharp coefficient is positive.
for a_norm_sq, h_integral, fourier_scale in (
    (Q(1), Q(1), Q(1)),
    (Q(3, 2), Q(5, 7), Q(1, 2)),
    (Q(7), Q(11, 3), Q(1, 4)),
):
    coefficient = 2 * fourier_scale**2 * h_integral**2 * a_norm_sq
    assert coefficient > 0

print("PASS: nonnegative nonzero axial profiles have strictly positive mean")
print("PASS: zero-mean nontrivial examples necessarily change sign")
print("PASS: the sharp projected logarithmic coefficient is positive")
print("LIMIT: finite rational examples illustrate, but do not replace, the analytic corollary")

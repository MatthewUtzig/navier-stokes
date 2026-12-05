#!/usr/bin/env python3
"""Exact-rational checks for the finite-radius positive-tail certificate."""
from fractions import Fraction as Q


def lower_tail_bound(sigma_lower, c_sigma_upper, radius0):
    assert radius0 >= 1
    l0 = sigma_lower - c_sigma_upper / radius0**2
    if l0 <= 0:
        return l0, None
    radius = 1
    while Q(2) * c_sigma_upper / radius**2 > l0:
        radius += 1
    return l0, radius


def check_case(sigma_lower, c_sigma_upper, radius0):
    l0, threshold = lower_tail_bound(
        sigma_lower, c_sigma_upper, radius0
    )
    assert l0 > 0 and threshold is not None
    for radius in range(threshold, threshold + 30):
        r = Q(radius)
        lower_sigma = l0 - c_sigma_upper / r**2
        assert lower_sigma >= l0 / 2


def main():
    check_case(Q(3), Q(2), Q(2))
    check_case(Q(5, 2), Q(1), Q(3))
    check_case(Q(7), Q(5), Q(2))
    # Nonpositive finite-radius margin must not be promoted to a certificate.
    l0, threshold = lower_tail_bound(Q(1), Q(5), Q(1))
    assert l0 <= 0 and threshold is None
    print("PASS: exact-rational positive-tail lower bound and radius threshold")


if __name__ == "__main__":
    main()

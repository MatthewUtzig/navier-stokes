#!/usr/bin/env python3
"""Exact-rational algebra checks for the finite-window peak-Laplacian barrier."""
from fractions import Fraction as F
from itertools import product


def check_pointwise_tracefree_bound():
    values = tuple(F(i, 2) for i in range(-4, 5))
    count = 0
    for l1, l2, l3 in product(values, repeat=3):
        if not (l1 >= l2 >= l3 and l1 + l2 + l3 == 0):
            continue
        s = l1 * l1 + l2 * l2 + l3 * l3
        for w1, w2, w3 in product(values, repeat=3):
            omega2 = w1 * w1 + w2 * w2 + w3 * w3
            k = omega2 / 2
            lhs = max(l1, F(0)) ** 2 * omega2
            rhs = F(1, 3) * (s + k) ** 2
            assert lhs <= rhs
            count += 1
    assert count > 1000
    # Sharp equality: S=diag(2,-1,-1), |Omega|^2=2 and |K|^2=|S|^2.
    s = F(6)
    omega2 = F(12)
    k = omega2 / 2
    lhs = F(4) * omega2
    rhs = F(1, 3) * (s + k) ** 2
    assert lhs == rhs
    return count


def check_time_cauchy_and_peak():
    samples = [
        ([F(1), F(2), F(3), F(5)], [F(2), F(1), F(4), F(3)]),
        ([F(1, 2), F(3, 2), F(5, 2)], [F(4), F(2), F(1)]),
        ([F(3), F(3), F(1), F(2)], [F(1), F(5), F(2), F(4)]),
    ]
    for xs, ys in samples:
        lhs = sum((x * y ** 3 for x, y in zip(xs, ys)), F(0))
        x2 = sum((x * x for x in xs), F(0))
        y2 = sum((y * y for y in ys), F(0))
        y6 = sum((y ** 6 for y in ys), F(0))
        ystar = max(ys)
        assert lhs * lhs <= x2 * y6
        assert y6 <= ystar ** 4 * y2
        assert lhs * lhs <= x2 * ystar ** 4 * y2


def check_weighted_cauchy():
    samples = [
        ([F(1), F(2), F(3)], [F(2), F(5), F(7)]),
        ([F(1, 3), F(4, 3), F(2)], [F(3), F(2), F(1, 2)]),
        ([F(5), F(1), F(2), F(4)], [F(1, 2), F(3), F(2), F(7)]),
    ]
    for ks, bs in samples:
        q = sum((k * k / b for k, b in zip(ks, bs)), F(0))
        assert sum(ks, F(0)) ** 2 <= q * sum(bs, F(0))


def check_endpoint_mean_identity():
    nu = F(2, 5)
    length = F(3, 2)
    abar, bbar = F(7, 4), F(5, 3)
    dbar, etabar = F(2, 7), F(1, 9)
    b0, b1 = F(9, 5), F(7, 6)
    mean = nu * abar + bbar / 4 + dbar - etabar + (b1 - b0) / (2 * length)
    integral = length * (nu * abar + bbar / 4 + dbar - etabar) + (b1 - b0) / 2
    assert integral == length * mean
    assert max(F(0), integral) ** 2 / (length * bbar) == (
        length * max(F(0), mean) ** 2 / bbar
    )

    robust_error = etabar + max(F(0), b0 - b1) / (2 * length)
    robust_mean = nu * abar + bbar / 4 + dbar - robust_error
    assert mean >= robust_mean


def check_optimizer():
    nus = (F(1, 7), F(1, 2), F(1), F(3, 2), F(5))
    cs = (F(1, 12), F(1, 4), F(2, 5), F(1), F(7, 3))
    ratios = (F(1, 20), F(1, 3), F(1), F(5, 2), F(11))
    for nu, c, r in product(nus, cs, ratios):
        assert 27 * (nu * r + c) ** 4 >= 256 * nu * c ** 3 * r
        rstar = c / (3 * nu)
        assert 27 * (nu * rstar + c) ** 4 == 256 * nu * c ** 3 * rstar
    # (9 sqrt(3)/4) * (16 sqrt(3)/9) = 12.
    assert F(9, 4) * F(16, 9) * 3 == 12


def main():
    pointwise = check_pointwise_tracefree_bound()
    check_time_cauchy_and_peak()
    check_weighted_cauchy()
    check_endpoint_mean_identity()
    check_optimizer()
    print("Finite-window peak-Laplacian barrier: exact-rational checks passed")
    print(f"trace-free pointwise cases: {pointwise}")
    print("time Cauchy/peak, weighted Cauchy, endpoint, and optimizer: passed")


if __name__ == "__main__":
    main()

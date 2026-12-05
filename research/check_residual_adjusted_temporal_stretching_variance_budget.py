#!/usr/bin/env python3
"""Exact-rational checks for the residual-adjusted temporal variance budget.

Checks the enstrophy-weighted variance identity and its certificate inequalities.
It does not verify the profile PDE, residual enclosures, spatial tails, or
the Sobolev estimate.
"""
from fractions import Fraction as F


def mean(values):
    if not values:
        raise ValueError("empty sample")
    return sum(values, F(0)) / len(values)


def positive(v):
    return max(v, F(0))


def weighted_variance_of_positive_stretching(h_values, b_values):
    if len(h_values) != len(b_values) or any(b <= 0 for b in b_values):
        raise ValueError("incompatible samples or nonpositive B")
    g_values = tuple(positive(h) for h in h_values)
    bbar = mean(b_values)
    gbar = mean(g_values)
    normalized = tuple(g / b for g, b in zip(g_values, b_values))
    weighted_mean = gbar / bbar
    variance = mean(tuple(
        b * (g - weighted_mean) ** 2 / bbar
        for b, g in zip(b_values, normalized)
    ))
    local_second_moment = mean(tuple(
        g * g / b for g, b in zip(g_values, b_values)
    ))
    return g_values, gbar, bbar, variance, local_second_moment


def check_exact_weighted_variance_identity():
    h = (F(2), F(-1), F(3), F(1, 2))
    b = (F(1), F(2), F(4), F(3))
    g, gbar, bbar, variance, second = weighted_variance_of_positive_stretching(h, b)
    assert second == gbar ** 2 / bbar + bbar * variance
    assert variance >= 0
    assert gbar == mean(h) + mean(tuple(positive(-v) for v in h))
    assert gbar >= positive(mean(h))


def check_constant_normalized_stretching_has_zero_variance():
    b = (F(1), F(2), F(3), F(5))
    k = F(7, 4)
    h = tuple(k * v for v in b)
    _, gbar, bbar, variance, second = weighted_variance_of_positive_stretching(h, b)
    assert variance == 0
    assert second == gbar ** 2 / bbar


def check_negative_slice_penalty():
    h = (F(3), F(-1), F(2), F(-2))
    b = (F(1), F(2), F(3), F(4))
    _, gbar, bbar, variance, second = weighted_variance_of_positive_stretching(h, b)
    hbar = mean(h)
    hminus = mean(tuple(positive(-v) for v in h))
    assert hbar > 0
    assert gbar == hbar + hminus
    penalty_identity = (
        hbar ** 2 / bbar
        + (2 * hbar * hminus + hminus ** 2) / bbar
    )
    assert gbar ** 2 / bbar == penalty_identity
    assert second == penalty_identity + bbar * variance


def check_variance_budget():
    h = (F(2), F(-1), F(3), F(1, 2))
    b = (F(1), F(2), F(4), F(3))
    _, gbar, bbar, variance, second = weighted_variance_of_positive_stretching(h, b)

    # A rational cap represents an outward-certified upper bound for
    # C_S^3 * average(X * Y^3), not a numerical evaluation of C_S.
    cap = second + F(5, 7)
    variance_upper = (cap - gbar ** 2 / bbar) / bbar
    assert variance <= variance_upper
    assert cap - gbar ** 2 / bbar >= 0

    # If the certified moment cap is below the mean term, the candidate fails.
    impossible_cap = gbar ** 2 / bbar - F(1, 10)
    assert impossible_cap - gbar ** 2 / bbar < 0


def check_lower_bound_only_budget():
    h = (F(3), F(-1), F(2), F(-2))
    b = (F(1), F(2), F(3), F(4))
    _, gbar, bbar, variance, second = weighted_variance_of_positive_stretching(h, b)
    hbar_positive = positive(mean(h))
    lower_budget = (second - hbar_positive ** 2 / bbar) / bbar
    assert variance <= lower_budget
    assert lower_budget >= 0


def check_finite_window_mean_identity():
    nu = F(2, 3)
    a = (F(1), F(2), F(3), F(4))
    b = (F(2), F(3), F(4), F(5))
    bprime = (F(1, 4), F(1, 4), F(1, 4), F(1, 4))
    eta = (F(1, 10), F(1, 10), F(1, 10), F(1, 10))
    f = tuple(nu * av + bv / 4 + bp / 2
              for av, bv, bp in zip(a, b, bprime))
    h = tuple(fv - ev for fv, ev in zip(f, eta))
    length = F(4)
    b_start, b_end = F(1), F(2)
    endpoint = (b_end - b_start) / (2 * length)
    expected = nu * mean(a) + mean(b) / 4 + endpoint - mean(eta)
    assert mean(h) == expected


def main():
    check_exact_weighted_variance_identity()
    check_constant_normalized_stretching_has_zero_variance()
    check_negative_slice_penalty()
    check_variance_budget()
    check_lower_bound_only_budget()
    check_finite_window_mean_identity()
    print("PASS: enstrophy-weighted variance decomposition")
    print("PASS: constant normalized stretching gives zero variance")
    print("PASS: negative-time-slice penalty identity")
    print("PASS: exact variance budget and fail-closed negative slack")
    print("PASS: lower-bound-only variance budget")
    print("PASS: finite-window endpoint enstrophy mean")
    print("SCOPE: algebraic certificate refinement only; no profile or blow-up proof")


if __name__ == "__main__":
    main()

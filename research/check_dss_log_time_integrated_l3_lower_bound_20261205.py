#!/usr/bin/env python3
"""Exact-rational checks for the logarithmic-time L3 lower-bound corollary.

This checks scalar consequences of the stated hypotheses only.  It does not
verify any Navier--Stokes profile, PDE estimate, numerical certificate, or
blow-up construction.
"""
from fractions import Fraction as F
from decimal import Decimal, getcontext
import math


def phase_density(b3: F, cu: F, alpha: F) -> F:
    if not (F(0) < alpha < b3 <= cu and cu > 0):
        raise ValueError("require 0 < alpha < b3 <= C_U")
    return (b3 - alpha) / (cu - alpha)


def window_spacing(kappa: F, period: F) -> int:
    if not (F(0) < kappa < F(1, 4) and period > 0):
        raise ValueError("require 0 < kappa < 1/4 and P > 0")
    return (2 * kappa * period).__floor__() + 1


def finite_sum_lower_bound(
    alpha: F, b3: F, cu: F, period: F, kappa: F, n0: int, count: int
) -> F:
    """Exact lower bound from count disjoint phase windows."""
    if not isinstance(n0, int) or n0 < 0 or not isinstance(count, int) or count < 0:
        raise ValueError("n0 and count must be nonnegative integers")
    if period <= 0:
        raise ValueError("P must be positive")
    delta = phase_density(b3, cu, alpha)
    spacing = window_spacing(kappa, period)
    # Integral over each good set: |G_j| >= delta*P and
    # sigma >= (n0+j*spacing)/(2*kappa).
    return (
        F(1) * delta * period / (2 * kappa)
        * (count * n0 + F(spacing * count * (count - 1), 2))
    )


def optimized_alpha_factor(b3: F, cu: F) -> Decimal:
    if not (F(0) < b3 <= cu):
        raise ValueError("require 0 < b3 <= C_U")
    getcontext().prec = 70
    B, C = Decimal(b3.numerator) / Decimal(b3.denominator), Decimal(cu.numerator) / Decimal(cu.denominator)
    return (C.sqrt() - (C - B).sqrt()) ** 2


def optimized_kappa_factor(period: F) -> F:
    if period <= 0:
        raise ValueError("P must be positive")
    q = (period / 2).__floor__()
    return max(F(q, 2) / period, period / (8 * (q + 1)))


def check_disjoint_windows():
    for period in (F(1, 3), F(1), F(3, 2), F(2), F(7, 2), F(10)):
        for kappa in (F(1, 100), F(1, 8), F(1, 5), F(249, 1000)):
            if not F(0) < kappa < F(1, 4):
                continue
            M = window_spacing(kappa, period)
            assert F(M, 2) / kappa > period
            for n0 in (0, 1, 7):
                for count in (1, 2, 5, 17):
                    exact = finite_sum_lower_bound(
                        F(1, 4), F(1, 2), F(1), period, kappa, n0, count
                    )
                    assert exact >= 0


def check_kappa_supremum():
    # The objective is increasing on each floor(r)-cell, r=2*kappa*P.
    # Its exact supremum is attained as a one-sided limit at a cell edge.
    for period in (F(1, 5), F(1), F(3, 2), F(2), F(9, 2), F(11)):
        q = (period / 2).__floor__()
        expected = max(F(q, 1) / (4 * period * period), F(1, 16 * (q + 1)))
        for j in range(1, 2000):
            kappa = F(j, 8000)
            if kappa >= F(1, 4):
                break
            value = kappa * kappa / window_spacing(kappa, period)
            assert value <= expected
        assert expected > 0


def check_optimized_combined_factor():
    for period in (F(1, 5), F(1), F(3, 2), F(2), F(9, 2), F(11)):
        q = (period / 2).__floor__()
        expected = max(F(q, 2) / period, period / (8 * (q + 1)))
        assert optimized_kappa_factor(period) == expected
        for j in range(1, 2000):
            kappa = F(j, 8000)
            if kappa >= F(1, 4):
                break
            combined = 2 * period * kappa * kappa / window_spacing(kappa, period)
            assert combined <= expected


def check_invalid_inputs():
    for args in ((F(0), F(1), F(1, 2)), (F(1, 2), F(1, 4), F(1, 8))):
        try:
            phase_density(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid phase-density inputs accepted: {args}")
    for kappa, period in ((F(0), F(1)), (F(1, 4), F(1)), (F(1, 8), F(0))):
        try:
            window_spacing(kappa, period)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid spacing inputs accepted: {(kappa, period)}")


def check_alpha_optimizer():
    for b3, cu in ((F(1, 4), F(1)), (F(2, 3), F(1)), (F(1), F(1))):
        getcontext().prec = 70
        B = Decimal(b3.numerator) / Decimal(b3.denominator)
        C = Decimal(cu.numerator) / Decimal(cu.denominator)
        target = optimized_alpha_factor(b3, cu)
        for j in range(1, 1000):
            alpha = b3 * F(j, 1000)
            if alpha >= b3:
                continue
            value = phase_density(b3, cu, alpha) * alpha
            v = Decimal(value.numerator) / Decimal(value.denominator)
            assert v <= target + Decimal("1e-60")


def check_quadratic_asymptotic_coefficient():
    # For n_j=n0+j*M, J windows give a quadratic finite sum.
    # The normalized limit is delta*P*kappa/M.
    for period in (F(1, 2), F(2), F(5)):
        for kappa in (F(1, 10), F(1, 5)):
            if kappa >= F(1, 4):
                continue
            alpha, b3, cu = F(1, 4), F(1, 2), F(1)
            delta = phase_density(b3, cu, alpha)
            M = window_spacing(kappa, period)
            n0 = 3
            for count in (100, 1000, 10000):
                lower = finite_sum_lower_bound(alpha, b3, cu, period, kappa, n0, count)
                sigma = F(n0 + (count - 1) * M, 2) / kappa + period
                normalized = lower / (sigma * sigma)
                limit = delta * period * kappa / M
                # Finite-window normalization converges to the asymptotic coefficient;
                # the first-window offset can put finite values on either side.
                assert abs(limit - normalized) < F(10, count)


def main():
    check_disjoint_windows()
    check_kappa_supremum()
    check_optimized_combined_factor()
    check_invalid_inputs()
    check_alpha_optimizer()
    check_quadratic_asymptotic_coefficient()
    print("PASS: exact rational disjoint-window spacing")
    print("PASS: exact rational finite-sum lower bounds")
    print("PASS: alpha optimizer dominates rational interior samples")
    print("PASS: kappa cellwise supremum dominates rational interior samples")
    print("PASS: quadratic logarithmic-time asymptotic coefficient")
    print("LIMIT: all checks are scalar algebra only; PDE hypotheses remain external")


if __name__ == "__main__":
    main()

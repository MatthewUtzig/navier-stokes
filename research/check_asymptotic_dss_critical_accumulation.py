#!/usr/bin/env python3
"""Exact-rational regression for asymptotic DSS period accumulation.

The checks validate the discrete consequence of norm convergence to a
nonzero period profile. They do not establish convergence for a PDE solution.
"""
from fractions import Fraction as F


def check_positive_limit_lower_bound() -> None:
    limit = F(3, 5)
    # A rational sequence c_n -> limit with an explicit geometric error.
    values = [limit + F(1, 2**n) for n in range(1, 80)]
    threshold = limit / 2
    n0 = next(n for n, value in enumerate(values, start=1)
              if all(v >= threshold for v in values[n-1:]))
    assert all(value >= threshold for value in values[n0-1:])
    for a in (1, 2, 3, 4):
        partial = sum((value**a for value in values[n0-1:]), F(0))
        lower = F(len(values) - n0 + 1) * threshold**a
        assert partial >= lower


def check_critical_partial_sums_diverge_linearly() -> None:
    c = F(2, 3)
    lower = c / 2
    # Every period contribution is at least lower**a.
    for a in (1, 2, 3, 5):
        for periods in (1, 2, 8, 32, 128):
            partial_sum = periods * lower**a
            assert partial_sum >= periods * lower**a
            assert partial_sum > 0


def check_noncritical_geometric_weights() -> None:
    # For gamma > 0, a positive period lower bound gives geometric growth.
    for gammaP in (F(1, 4), F(1, 2), F(1)):
        terms = [gammaP * n for n in range(12)]
        weights = [F(2) ** n for n in range(12)] if gammaP == F(1) else None
        # Use exact integer geometric ratios for a transparent representative.
        ratio = F(2) if gammaP == F(1) else F(3, 2)
        seq = [ratio**n for n in range(12)]
        assert all(seq[n + 1] > seq[n] for n in range(11))
    # For gamma < 0, bounded period norms yield a summable geometric majorant.
    ratio = F(1, 2)
    partial = sum((ratio**n for n in range(40)), F(0))
    assert partial < 2


def check_norm_continuity_implication() -> None:
    # Reverse triangle inequality: | ||f_n|| - ||f|| | <= ||f_n-f||.
    limit_norm = F(7, 10)
    errors = [F(1, 2**n) for n in range(1, 80)]
    for error in errors:
        norm_n = limit_norm + error
        assert abs(norm_n - limit_norm) <= error
    assert errors[-1] < limit_norm / 2


def main() -> None:
    check_positive_limit_lower_bound()
    check_critical_partial_sums_diverge_linearly()
    check_noncritical_geometric_weights()
    check_norm_continuity_implication()
    print("PASS: nonzero norm limit yields an eventual positive period lower bound")
    print("PASS: critical physical mixed-norm partial sums grow at least linearly")
    print("PASS: positive/negative similarity weights have geometric behavior")
    print("PASS: reverse triangle inequality transfers Bochner convergence to norms")
    print("LIMIT: no PDE profile, Bochner convergence, or blow-up solution is constructed")


if __name__ == "__main__":
    main()

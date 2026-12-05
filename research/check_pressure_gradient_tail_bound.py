#!/usr/bin/env python3
"""Exact rational exponent checks for PRESSURE_GRADIENT_TAIL_BOUND.md.

The kernel decomposition and cancellation estimates are proved in the note.
This script checks only the piecewise power bookkeeping and critical cases.
"""
from fractions import Fraction as F


def pressure_decay_exponent(alpha: F) -> tuple[F, bool]:
    """Return gamma for O(r**-gamma), and whether a log factor is present."""
    threshold = F(3, 2)
    if alpha < threshold:
        return 2 * alpha + 1, False
    if alpha == threshold:
        return F(4), True
    return F(4), False


def check_piecewise_bounds() -> None:
    samples = (
        F(1, 4),
        F(1, 2),
        F(1),
        F(5, 4),
        F(3, 2),
        F(2),
        F(3),
        F(7, 2),
        F(15, 4),
    )
    for alpha in samples:
        gamma, has_log = pressure_decay_exponent(alpha)
        assert gamma > alpha, (alpha, gamma, has_log)
        assert has_log == (alpha == F(3, 2))


def check_critical_and_gap_cases() -> None:
    gamma, has_log = pressure_decay_exponent(F(1))
    assert gamma == F(3)
    assert not has_log

    # The r^-3 pressure gradient is lower order than every r^-beta,
    # 1 < beta < 3, in the subleading profile equation.
    for beta in (F(5, 4), F(3, 2), F(2), F(5, 2), F(11, 4)):
        assert F(1) < beta < F(3)
        assert gamma > beta

    # At alpha=4 the estimate O(r^-4) is no longer o(r^-alpha).
    gamma4, _ = pressure_decay_exponent(F(4))
    assert gamma4 == F(4)


def main() -> None:
    check_piecewise_bounds()
    check_critical_and_gap_cases()
    print("PASS: exact rational pressure-tail exponent comparisons")
    print("NOTE: singular-integral cancellation and derivative hypotheses are analytic")


if __name__ == "__main__":
    main()

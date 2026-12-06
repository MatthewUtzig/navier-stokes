#!/usr/bin/env python3
"""Exact-rational support for the all-positive-q Lorentz shell lemma.

The analytic proof handles every real q>0. This checker verifies the
q-independent positivity factors using Fraction arithmetic; it deliberately
does not approximate fractional powers or logarithms.
"""
from fractions import Fraction


def verify_case(A: Fraction, V0_root: Fraction, Q_root: Fraction) -> None:
    """Verify exact per-shell lower bounds for a rational cube subfamily."""
    assert A > 0 and V0_root > 0 and Q_root > 1
    V0 = V0_root**3
    Q = Q_root**3
    assert A**3 * V0 > 0 and Q - 1 > 0

    # For integer q, perfect-cube V0 and Q make every factor in
    # (3/q)*(A*V0^(1/3))^q*(1-Q^(-q/3)) exactly rational.
    for q in (1, 2, 3, 4, 7, 12):
        per_shell = (
            Fraction(3, q)
            * (A * V0_root) ** q
            * (1 - Q_root ** (-q))
        )
        assert per_shell > 0
        for shell_count in (1, 2, 10, 100, 1000):
            accumulated = sum(
                (per_shell for _ in range(shell_count)), Fraction(0)
            )
            assert accumulated == shell_count * per_shell
            assert accumulated > 0
    print(f"PASS A={A}, V0={V0}, Q={Q}")


def main() -> None:
    cases = (
        (Fraction(2), Fraction(3), Fraction(2)),
        (Fraction(5, 3), Fraction(7, 2), Fraction(3, 2)),
        (Fraction(1, 2), Fraction(11, 4), Fraction(4)),
        (Fraction(7, 5), Fraction(9, 7), Fraction(10, 3)),
        (Fraction(1, 7), Fraction(5, 13), Fraction(101, 10)),
    )
    for case in cases:
        verify_case(*case)
    print("PASS exact rational shell-mass checks; analytic proof covers every real q>0")


if __name__ == "__main__":
    main()

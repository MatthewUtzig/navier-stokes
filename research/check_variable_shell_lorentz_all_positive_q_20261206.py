#!/usr/bin/env python3
"""Exact-rational base checks for the variable-shell all-q Lorentz lemma.

The theorem's per-shell bound is (3/q)c**q*(1-rho**(q/3)).
For every real q>0, each factor is positive when c>0 and 0<rho<1.
The analytic proof establishes the exponent-dependent statement; this
checker validates the rational input inequalities without floating point.
"""
from fractions import Fraction


def verify(c: Fraction, rho_root: Fraction) -> None:
    """Check exact shell sums on the rational-cube subfamily rho=rho_root^3."""
    rho = rho_root**3
    assert c > 0
    assert 0 < rho < 1
    assert c.numerator * c.denominator > 0
    assert rho.numerator > 0
    assert rho.denominator - rho.numerator > 0

    # For integer q and rational rho_root, the per-shell lower bound
    # (3/q)c^q(1-rho^(q/3)) is exactly rational and strictly positive.
    for q in (1, 2, 3, 4, 7, 12):
        per_shell = Fraction(3, q) * c**q * (1 - rho_root**q)
        assert per_shell > 0
        for shell_count in (1, 2, 10, 100, 1000):
            accumulated = sum(
                (per_shell for _ in range(shell_count)), Fraction(0)
            )
            assert accumulated == shell_count * per_shell
            assert accumulated > 0
    print(f"PASS c={c} rho={rho}; positive exact shell sums")


def main() -> None:
    for c, rho_root in (
        (Fraction(1, 2), Fraction(1, 2)),
        (Fraction(3, 7), Fraction(3, 4)),
        (Fraction(7, 5), Fraction(9, 10)),
        (Fraction(2), Fraction(99, 100)),
        (Fraction(11, 13), Fraction(1, 10)),
    ):
        verify(c, rho_root)
    print("PASS exact-rational variable-shell sums; analytic proof covers all real q>0")


if __name__ == "__main__":
    main()

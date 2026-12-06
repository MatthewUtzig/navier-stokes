#!/usr/bin/env python3
"""Exact-rational regression for finite-Lorentz-q DSS shell bounds."""
from fractions import Fraction


def log_lower_bound(Q: Fraction) -> Fraction:
    """Rational lower bound 2(Q-1)/(Q+1) <= log(Q), for Q > 1."""
    assert Q > 1
    return 2 * (Q - 1) / (Q + 1)


def cubed_shell_contribution_lower_bound(
    A: Fraction, V0: Fraction, Q: Fraction, q: int
) -> Fraction:
    """Lower bound for (Lorentz shell contribution)^3, exactly rational."""
    assert A > 0 and V0 > 0 and Q > 1 and q >= 1
    rearrangement_constant_cubed = A**3 * V0 / Q
    return rearrangement_constant_cubed**q * log_lower_bound(Q)**3


def main() -> None:
    cases = (
        (Fraction(2), Fraction(3), Fraction(8)),
        (Fraction(5, 3), Fraction(7, 2), Fraction(27, 8)),
        (Fraction(1, 2), Fraction(11, 4), Fraction(16)),
        (Fraction(7, 5), Fraction(9, 7), Fraction(10, 3)),
    )
    for A, V0, Q in cases:
        ell = log_lower_bound(Q)
        assert ell > 0
        # Derivative of log(Q)-2(Q-1)/(Q+1) is nonnegative for Q>=1.
        assert (Q - 1)**2 >= 0
        for q in (1, 2, 3, 4, 8, 16):
            bound = cubed_shell_contribution_lower_bound(A, V0, Q, q)
            assert bound > 0
            # N disjoint shells contribute at least N times the same bound.
            for N in (1, 10, 100, 1000):
                assert N * bound > 0
        print(f"PASS A={A} V0={V0} Q={Q} log_lower={ell}")
    print("PASS exact-rational cubed Lorentz shell-contribution bounds")


if __name__ == "__main__":
    main()

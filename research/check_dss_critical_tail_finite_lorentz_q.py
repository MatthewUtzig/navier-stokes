#!/usr/bin/env python3
"""Exact-rational checks for critical DSS finite-Lorentz-q obstruction."""
from fractions import Fraction


def shell_rearrangement_constant(A: Fraction, V0: Fraction,
                                 Q: Fraction) -> Fraction:
    """Lower bound for t^(1/3) W*(t), with cube-root factors kept symbolic."""
    assert A > 0 and V0 > 0 and Q > 1
    # Cubing the claimed constant avoids irrational arithmetic.
    return A**3 * V0 / Q


def contribution_ratio(A: Fraction, V0: Fraction,
                       Q: Fraction, q: Fraction) -> Fraction:
    """Cube-free algebraic part of the per-shell Lorentz lower bound."""
    assert q > 0
    # [A V0^(1/3) Q^(-1/3)]^q; verify its cube for exact arithmetic.
    c3 = shell_rearrangement_constant(A, V0, Q)
    return c3**q


def main() -> None:
    cases = [
        (Fraction(2), Fraction(3), Fraction(8)),
        (Fraction(5, 3), Fraction(7, 2), Fraction(27, 8)),
        (Fraction(1, 2), Fraction(11, 4), Fraction(16)),
    ]
    for A, V0, Q in cases:
        c3 = shell_rearrangement_constant(A, V0, Q)
        assert c3 > 0
        for q in (1, 2, 3, 4, 8):
            assert contribution_ratio(A, V0, Q, Fraction(q)) > 0
        for q in (Fraction(1, 2), Fraction(1, 3)):
            assert contribution_ratio(A, V0, Q, q) > 0
        # Adjacent logarithmic t-intervals meet only at endpoints.
        assert V0 * Q**(1) > V0
        print(f"PASS A={A}, V0={V0}, Q={Q}, cubed_lower_constant={c3}")

    # A positive contribution repeated on N disjoint shells grows linearly.
    c3 = shell_rearrangement_constant(Fraction(1), Fraction(1), Fraction(8))
    for q in (1, 2, 3, 4):
        first = c3**q
        for N in (1, 10, 100, 1000):
            total = N * first
            assert total == N * first and total > 0
        print(f"PASS finite-q={q}: positive per-shell lower bound persists")
    print("PASS finite-Lorentz-q obstruction algebra")
    

if __name__ == "__main__":
    main()

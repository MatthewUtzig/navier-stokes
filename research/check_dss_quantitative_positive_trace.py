#!/usr/bin/env python3
"""Exact-rational checker for the finite-radius positive-trace bound."""
from fractions import Fraction as F


def certified_trace_lower_bound(
    s_lower: F, error_constant_upper: F, radius: F, trace_valid_from: F
) -> F:
    if s_lower <= 0:
        raise ValueError("trace lower endpoint must be positive")
    if error_constant_upper < 0:
        raise ValueError("error constant must be nonnegative")
    if radius <= 0 or radius < trace_valid_from:
        raise ValueError("radius is outside the analytic trace-error range")
    return s_lower - error_constant_upper / (radius * radius)


def main() -> None:
    # A synthetic exact-rational example checks the formula only.
    # These are not Navier-Stokes certificate values.
    s_lower = F(3, 10)
    error_upper = F(1, 20)
    radius = F(2)
    trace_valid_from = F(1)
    lower = certified_trace_lower_bound(
        s_lower, error_upper, radius, trace_valid_from
    )
    assert lower == F(23, 80)
    assert lower > 0

    # If the interval/error enclosure is too weak, report inconclusive;
    # never reinterpret a nonpositive lower bound as evidence L <= 0.
    inconclusive = certified_trace_lower_bound(
        F(1, 100), F(1), F(2), F(1)
    )
    assert inconclusive <= 0

    # The explicit phase-mass constant from the fixed-phase lemma.
    period = F(4)
    phase_mass_constant = lower / (2 * period)
    assert phase_mass_constant == F(23, 640)

    print("PASS: exact-rational trace lower-bound and phase-mass interface.")


if __name__ == "__main__":
    main()

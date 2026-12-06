#!/usr/bin/env python3
"""Exact-rational checks for the dyadic DSS shell phase-persistence lemma.

This checks only the constants in the conditional estimate. It does not
verify the radial finite-part identity or the profile's pointwise envelope.
"""
from fractions import Fraction as F


PI_UPPER = F(22, 7)


def exact_positive(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, F)):
        raise ValueError(f"{name} must be an exact integer or Fraction")
    value = F(value)
    if value <= 0:
        raise ValueError(f"{name} must be positive")
    return value


def shell_phase_threshold(period, tail_coefficient):
    period = exact_positive(period, "period")
    tail_coefficient = exact_positive(tail_coefficient, "tail coefficient")
    return tail_coefficient / (4 * period)


def shell_phase_measure_lower(tail_coefficient, envelope_constant):
    tail_coefficient = exact_positive(tail_coefficient, "tail coefficient")
    envelope_constant = exact_positive(envelope_constant, "envelope constant")
    # C2 <= 4*(22/7)*C0^2; delta = L/(4*C2).
    return tail_coefficient / (16 * PI_UPPER * envelope_constant ** 2)


def check_exact_constants():
    cases = (
        (F(2, 3), F(5, 4), F(3, 2)),
        (F(7, 5), F(2), F(4)),
        (F(1, 10), F(3, 7), F(5, 2)),
    )
    for tail, envelope, period in cases:
        threshold = shell_phase_threshold(period, tail)
        delta = shell_phase_measure_lower(tail, envelope)
        upper = 4 * PI_UPPER * envelope ** 2
        assert threshold * period == tail / 4
        assert upper * delta == tail / 4
        assert threshold > 0 and delta > 0


def check_invalid_inputs():
    for args in ((0, 1), (1, 0), (F(-1), 1), (1, F(-1)), (True, 1), (1.0, 2)):
        try:
            shell_phase_measure_lower(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid exact inputs accepted: {args}")
    for args in ((0, 1), (1, 0), (F(1), 1.0)):
        try:
            shell_phase_threshold(*args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid threshold inputs accepted: {args}")


def main():
    check_exact_constants()
    check_invalid_inputs()
    print("PASS: exact dyadic-shell phase threshold")
    print("PASS: positive phase-measure lower bound using pi < 22/7")
    print("PASS: invalid and floating-point inputs fail closed")
    print("LIMIT: finite-part law and profile envelope remain hypotheses")


if __name__ == "__main__":
    main()

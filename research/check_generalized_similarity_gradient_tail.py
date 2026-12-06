#!/usr/bin/env python3
"""Exact rational scaling checks for similarity-gradient tails in 3D."""
from fractions import Fraction


def gradient_norm_power(beta: Fraction) -> tuple[Fraction, bool]:
    """Return tau exponent and whether a sqrt(log(1/tau)) factor occurs.

    Assumes |grad_y U| >= c |y|^{-beta} on
    R0 <= |y| <= R1/sqrt(tau), over a fixed positive-area angular patch.
    """
    if beta <= 0:
        raise ValueError("beta must be positive")
    threshold = Fraction(3, 2)
    if beta < threshold:
        return beta / 2 - 1, False
    if beta == threshold:
        return Fraction(-1, 4), True
    return Fraction(-1, 4), False


def radial_integral_power(beta: Fraction) -> Fraction | None:
    """Power of tau in I_beta when beta > 3/2; None otherwise."""
    if beta <= Fraction(3, 2):
        return None
    return (Fraction(3) - 2 * beta) / 2


def main() -> None:
    cases = [
        (Fraction(1, 2), Fraction(-3, 4), False),
        (Fraction(1), Fraction(-1, 2), False),
        (Fraction(4, 3), Fraction(-1, 3), False),
        (Fraction(3, 2), Fraction(-1, 4), True),
        (Fraction(5, 3), Fraction(-1, 4), False),
        (Fraction(2), Fraction(-1, 4), False),
        (Fraction(3), Fraction(-1, 4), False),
    ]
    for beta, expected_power, expected_log in cases:
        got = gradient_norm_power(beta)
        assert got == (expected_power, expected_log), (beta, got)
        print(f"PASS beta={beta}: tau^{got[0]}, sqrt_log={got[1]}")

    for beta in (Fraction(5, 3), Fraction(2), Fraction(7, 3), Fraction(4)):
        integral_power = radial_integral_power(beta)
        assert integral_power is not None
        # Squared norm exponent: beta-2 + (3-2 beta)/2 = -1/2.
        squared_norm_power = beta - 2 + integral_power
        assert squared_norm_power == Fraction(-1, 2)
        print(f"PASS beta={beta}: squared H1 exponent={squared_norm_power}")

    assert gradient_norm_power(Fraction(2)) == (Fraction(-1, 4), False)
    assert gradient_norm_power(Fraction(3, 2)) == (Fraction(-1, 4), True)
    print("PASS critical radial-integrability transition beta=3/2")


if __name__ == "__main__":
    main()

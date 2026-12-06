#!/usr/bin/env python3
"""Exact-rational checks for the self-normalized Hölder tail lemma."""
from fractions import Fraction as F


def exact_pulse_energy(alpha: F, amplitude: F, holder: F) -> F:
    # E = C_alpha * L^(-1/alpha) * a^(2+1/alpha).
    inv = 1 / alpha
    if not (0 < alpha <= 1 and inv.denominator == 1 and amplitude > 0 and holder > 0):
        raise ValueError("require 0 < alpha <= 1, integer 1/alpha, and positive a/L")
    coefficient = 4 * alpha**2 / ((alpha + 1) * (2 * alpha + 1))
    return coefficient * amplitude ** (2 + inv.numerator) / holder**inv.numerator


def check():
    cases = [
        (F(1), F(1, 2), F(1), F(1, 12)),
        (F(1, 2), F(1, 2), F(1), F(1, 48)),
    ]
    for alpha, a, L, expected in cases:
        energy = exact_pulse_energy(alpha, a, L)
        assert energy == expected, (alpha, energy, expected)
        A = a * a
        inv = 1 / alpha
        coefficient = 4 * alpha**2 / ((alpha + 1) * (2 * alpha + 1))
        assert energy == coefficient * A * a**inv.numerator / L**inv.numerator
        print(f"PASS alpha={alpha}: A={A}, E={energy}, sharp exponent={2*alpha/(2*alpha+1)}")

    # The improved exponent is strictly larger than the old global-M exponent.
    for alpha in (F(1, 2), F(1), F(1, 3), F(1, 4)):
        new = 2 * alpha / (2 * alpha + 1)
        old = alpha / (alpha + 1)
        assert new > old
        print(f"PASS alpha={alpha}: new={new} > old={old}")

    # Exact boundary between the local-Hölder and finite-period regimes.
    P, L, alpha = F(2), F(3, 2), F(1)
    threshold = (4 * L * (P / 2) ** alpha) ** 2
    delta = (threshold ** F(1, 2) / (4 * L)) ** (1 / alpha)
    assert delta == P / 2
    print(f"PASS regime boundary: A*={threshold}, delta=P/2={delta}")


if __name__ == "__main__":
    check()

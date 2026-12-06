#!/usr/bin/env python3
"""Exact-rational checks of constants in the DSS Hardy-gap lemma.

Checks arithmetic and the scalar sharpness example only. It does not
verify the PDE enstrophy identity, Hardy's inequality, or profile hypotheses.
"""
from fractions import Fraction as Q


def derive(c2: Q, b: Q, nu: Q, cap: Q, threshold: Q):
    assert c2 > 0 and b > 0 and nu > 0
    pi_upper = Q(22, 7)
    radius = max(Q(1), Q(176, 7) * c2 / b)
    tail = 4 * pi_upper * c2 / radius
    assert tail <= b / 2
    gamma = Q(1, 8) / radius**2
    mean = Q(1, 4) + nu * gamma
    assert cap >= mean
    assert threshold < mean and cap > threshold
    fraction = (mean - threshold) / (cap - threshold)
    assert 0 < fraction <= 1
    # The extremal two-point distribution saturates both bounds.
    p = fraction
    weighted_mean = (1 - p) * threshold + p * cap
    assert weighted_mean == mean
    assert p * (cap - threshold) == mean - threshold
    return radius, gamma, mean, fraction


def main():
    cases = [
        (Q(1), Q(1, 2), Q(1), Q(1), Q(1, 4)),       # radius > 1
        (Q(1, 100), Q(1), Q(1), Q(1), Q(1, 4)),     # radius = 1
        (Q(3, 5), Q(2, 3), Q(1), Q(3, 4), Q(1, 8)),
        (Q(1, 4), Q(1, 2), Q(2), Q(1), Q(1, 4)),
    ]
    for case in cases:
        radius, gamma, mean, fraction = derive(*case)
        print(f"PASS R={radius} gamma={gamma} m={mean} F>={fraction}")
    # The cap obstruction is strict: a cap below m must be rejected.
    c2, b, nu = Q(1), Q(1, 2), Q(1)
    radius = max(Q(1), Q(176, 7) * c2 / b)
    mean = Q(1, 4) + nu / (8 * radius**2)
    try:
        derive(c2, b, nu, mean - Q(1, 1000), Q(0))
    except AssertionError:
        print("PASS incompatible strain cap rejected")
    else:
        raise AssertionError("cap below the required mean was accepted")
    print("PASS exact-rational Hardy-gap arithmetic")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational radial-tail integrability regressions; not a PDE proof."""
from fractions import Fraction as Q


def radial_power(power: Q) -> str:
    if power < -1:
        return "finite"
    if power == -1:
        return "log-divergent"
    return "power-divergent"


def main() -> None:
    velocity_l3 = Q(2) - 3 * Q(1)
    gradient_l2 = Q(2) - 2 * Q(2)
    assert velocity_l3 == -1
    assert radial_power(velocity_l3) == "log-divergent"
    assert gradient_l2 == -2
    assert radial_power(gradient_l2) == "finite"
    for d in range(2, 8):
        for p in range(1, 9):
            beta = Q(d, p)
            assert radial_power(Q(d - 1) - beta * p) == "log-divergent"
            assert radial_power(Q(d - 1) - (beta + Q(1, 10)) * p) == "finite"
    A, C, delta, r1 = Q(3, 2), Q(5), Q(1, 2), Q(100)
    assert C / (r1 ** delta) <= A / 2
    print("PASS: r^-1 velocity L3 logarithmic divergence")
    print("PASS: r^-2 gradient L2 tail integrability")
    print("PASS: general radial threshold and angular remainder cutoff")


if __name__ == "__main__":
    main()

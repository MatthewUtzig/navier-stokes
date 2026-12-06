#!/usr/bin/env python3
"""Exact-rational check of the dyadic spacetime concentration exponents.

This is a scaling regression test, not a PDE solver or blowup certificate.
"""
from fractions import Fraction


def scales(k: int) -> tuple[Fraction, Fraction, Fraction]:
    if type(k) is not int or k < 1:
        raise ValueError("k must be a positive integer")
    epsilon = Fraction(1, 2 ** (2 * k))
    delta = Fraction(1, 2 ** (k + 1))
    # epsilon = 2^(-2k), hence epsilon^(-3/2) = 2^(3k) exactly.
    lorentz_contribution = delta * (2 ** (3 * k))
    return epsilon, delta, lorentz_contribution


def main() -> None:
    n = 24
    contributions = []
    total_l2_time_squared = Fraction(0)
    for k in range(1, n + 1):
        epsilon, delta, contribution = scales(k)
        assert epsilon > 0 and delta > 0
        assert contribution == Fraction(2 ** (2 * k - 1), 1)
        total_l2_time_squared += delta
        contributions.append(contribution)

    assert total_l2_time_squared == Fraction(1, 2) * (1 - Fraction(1, 2 ** n))
    assert total_l2_time_squared < Fraction(1, 2)
    assert sum(contributions) == Fraction(2 ** (2 * n + 2) - 4, 6)
    assert contributions[-1] > contributions[0]
    print("PASS: exact dyadic scales")
    print(f"partial_sums={n}")
    print(f"sum_delta={total_l2_time_squared}")
    print(f"last_lorentz_weight={contributions[-1]}")
    print(f"lorentz_weight_sum={sum(contributions)}")
    print("Interpretation: energy-level pulse costs stay summable; critical Lorentz costs diverge.")


if __name__ == "__main__":
    main()

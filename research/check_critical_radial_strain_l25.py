#!/usr/bin/env python3
"""Exact-rational regression checks for the critical radial-strain absorption."""
from fractions import Fraction


def threshold_over_nu_c5(p: int) -> Fraction:
    """Largest A/(nu/C5) allowed by the p-th energy inequality."""
    if p < 2:
        raise ValueError("the tested hierarchy assumes p >= 2")
    return Fraction(2 * (p - 1), p)


def main() -> None:
    ps = (2, 3, 4, 5, 8, 16, 32, 128, 1024)
    thresholds = [threshold_over_nu_c5(p) for p in ps]
    assert thresholds[0] == 1
    assert all(x >= 1 for x in thresholds)
    assert thresholds == sorted(thresholds)
    assert all(x < 2 for x in thresholds)
    assert thresholds[-1] == Fraction(1023, 512)

    d = 5
    potential_exponent = Fraction(d, 2)
    spatial_scaling_exponent = Fraction(2) - Fraction(d, 1) / potential_exponent
    assert potential_exponent == Fraction(5, 2)
    assert spatial_scaling_exponent == 0

    for p in ps:
        assert threshold_over_nu_c5(p) >= threshold_over_nu_c5(2)

    print("PASS: p-dependent absorption thresholds", list(zip(ps, thresholds)))
    print("PASS: minimum threshold occurs at p=2 and equals nu/C5")
    print("PASS: L^(5/2) potential is NS-scale invariant in the 5D lift")


if __name__ == "__main__":
    main()

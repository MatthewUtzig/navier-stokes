#!/usr/bin/env python3
"""Exact-rational regression for the near-rho=1/3 gradient-cap asymptotic."""
from fractions import Fraction as F

from check_rational_interval_gradient_cap_root import certified_root_bracket


def main() -> None:
    c = F(1, 4)
    target = F(4, 3)
    epsilons = (F(1, 100), F(1, 1000), F(1, 10000), F(1, 100000))
    previous_upper = None

    for index, epsilon in enumerate(epsilons):
        rho = F(1, 3) - epsilon
        bracket = certified_root_bracket(
            c, rho, tolerance=F(1, 10**18), bits=256
        )
        assert bracket is not None
        q_lo, q_hi = bracket
        assert q_lo <= q_hi
        scaled_lo = q_lo * epsilon * epsilon / (c * c)
        scaled_hi = q_hi * epsilon * epsilon / (c * c)

        # The exact interval enclosure lies below the limiting coefficient.
        assert scaled_hi < target
        # As epsilon decreases, the certified intervals move monotonically
        # upward toward 4/3 without overlapping the preceding interval.
        if previous_upper is not None:
            assert previous_upper < scaled_lo
        previous_upper = scaled_hi

        if index == len(epsilons) - 1:
            assert scaled_lo > target * (1 - F(1, 10000))

    print("PASS: exact-rational root brackets for rho approaching 1/3")
    print("PASS: scaled Q_min intervals increase and remain below 4/3")
    print("PASS: final lower bound is within 1e-4 of the asymptotic coefficient")


if __name__ == "__main__":
    main()

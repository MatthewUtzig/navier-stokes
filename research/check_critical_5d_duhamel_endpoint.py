#!/usr/bin/env python3
"""Exact-rational regression for the 5D order-one heat endpoint."""
from fractions import Fraction as F


def exponent(d: int, p: F, q: F) -> F:
    return F(1, 2) + F(d, 2) * (1 / p - 1 / q)


def main() -> None:
    p = F(5, 2)
    cases = {4: F(7, 8), 5: F(1, 1), 6: F(13, 12)}
    for q, expected in cases.items():
        got = exponent(5, p, F(q, 1))
        assert got == expected, (q, got, expected)
        assert (got < 1) == (q == 4)
    # The critical pair is exactly logarithmic, not strictly integrable.
    assert exponent(5, p, F(5, 1)) == 1
    print("PASS: q=4 gives 7/8 (time-integrable)")
    print("PASS: q=5 gives 1 (endpoint logarithmic divergence)")
    print("PASS: q=6 gives 13/12 (more singular)")
    print("CLASSIFICATION: absolute Duhamel estimate alone does not close L^1_t L^{5,1}_x")


if __name__ == "__main__":
    main()

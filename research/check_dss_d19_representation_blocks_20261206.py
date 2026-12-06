#!/usr/bin/env python3
"""Exact modular checks for the D19 irreducible-character pairing."""

from __future__ import annotations

N = 19


def reflect_pair(pair: tuple[int, int]) -> tuple[int, int]:
    """The reflection J exchanges the C19 characters k and -k."""
    return pair[1], pair[0]


def verify() -> None:
    # The two one-dimensional representations have r=1 and J=+/-1.
    for j_sign in (-1, 1):
        assert j_sign * j_sign == 1
        r_exponent = 0  # the rotation acts trivially in both 1D representations
        assert (-r_exponent) % N == r_exponent

    # In each 2D irrep, r has eigencharacters (k,-k), and J swaps them.
    for k in range(1, 10):
        pair = (k % N, (-k) % N)
        reflected = reflect_pair(pair)

        assert reflected == ((-k) % N, k % N)
        assert reflect_pair(reflected) == pair
        assert reflected != pair  # 19 is odd, so no nonzero k is self-paired.

        # The conjugation relation J r J = r^(-1) is the swap
        # (k,-k) -> (-k,k), all arithmetic being modulo 19.
        assert (reflected[0] + pair[0]) % N == 0
        assert (reflected[1] + pair[1]) % N == 0

    # Every nontrivial character belongs to exactly one pair {k,-k}.
    covered: set[int] = set()
    for k in range(1, 10):
        pair = {k, (-k) % N}
        assert len(pair) == 2
        assert not (covered & pair)
        covered |= pair
    assert covered == set(range(1, N))

    # D_19 has two 1D irreps and nine 2D irreps:
    # sum(dim(rho)^2) = 2*1^2 + 9*2^2 = 38 = |D_19|.
    assert 2 * 1**2 + 9 * 2**2 == 2 * N

    print("PASS: D19 relations, character pairing, and irreducible dimension sum.")


if __name__ == "__main__":
    verify()

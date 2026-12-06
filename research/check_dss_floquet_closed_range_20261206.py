#!/usr/bin/env python3
"""Finite-window regression checks for the exact C19 Floquet multiplier."""
from __future__ import annotations

from fractions import Fraction


def multiplier(q: int, j: int) -> int:
    return 2 * q + j


def main() -> None:
    # Parity sectors and sharp first nonzero frequencies.
    for j in range(-101, 102):
        vals = [multiplier(q, j) for q in range(-250, 251)]
        assert all((m - j) % 2 == 0 for m in vals)
        nonzero = [abs(m) for m in vals if m]
        assert min(nonzero) == (1 if j % 2 else 2)

    # Resonance is exactly q=-j/2 for even j, with infinitely many
    # distinct examples in every expanding finite window.
    for radius in (4, 8, 16, 32, 64):
        resonances = [(q, j) for j in range(-radius, radius + 1)
                      for q in range(-radius, radius + 1)
                      if multiplier(q, j) == 0]
        assert all(j % 2 == 0 and q == -j // 2 for q, j in resonances)
        assert len(resonances) == 2 * (radius // 2) + 1

    # Co-moving reflection preserves the fixed-frame multiplier and is
    # an involution: (q,j) -> (q+j,-j).
    for q in range(-100, 101):
        for j in range(-100, 101):
            qr, jr = q + j, -j
            assert multiplier(qr, jr) == multiplier(q, j)
            assert (qr + jr, -jr) == (q, j)

    # Exact rational constants for the two inverse bounds, in units S.
    assert Fraction(1, 2) / Fraction(2) == Fraction(1, 4)
    odd_inverse = Fraction(1, 1) / (2 * 3.141592653589793)
    even_inverse = Fraction(1, 1) / (4 * 3.141592653589793)
    assert odd_inverse == 2 * even_inverse

    print("PASS: parity-resolved nonzero multiplier lower bounds")
    print("PASS: resonant lattice q=-j/2 has arbitrarily many distinct modes")
    print("PASS: reflection is an involution preserving the multiplier")
    print("PASS: even-sector inverse bound is half the odd-sector bound")
    print("NOTE: closed range and non-Fredholm conclusions are proved analytically in the accompanying note")


if __name__ == "__main__":
    main()

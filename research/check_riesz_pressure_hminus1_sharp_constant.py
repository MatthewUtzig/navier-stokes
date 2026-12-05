#!/usr/bin/env python3
"""Exact-rational finite regression for the sharp Riesz pressure multiplier.

Checks rank-one projector Frobenius norm and contraction on deterministic
integer tensor samples. The Fourier/Plancherel argument is proved in the
accompanying note; this finite checker is not a substitute for that proof.
"""
from fractions import Fraction
from itertools import product


def main() -> None:
    vectors = [v for v in product(range(-2, 3), repeat=3) if any(v)]
    tensors = [tuple((k * (i + 3) + 2 * i * i) % 7 - 3 for i in range(9))
               for k in range(257)]
    checked = 0
    for v in vectors:
        norm2 = sum(x * x for x in v)
        projector = [[Fraction(v[i] * v[j], norm2) for j in range(3)]
                     for i in range(3)]
        pnorm2 = sum(x * x for row in projector for x in row)
        assert pnorm2 == 1
        for flat in tensors:
            a = [list(map(Fraction, flat[3*i:3*i+3])) for i in range(3)]
            contraction = sum(projector[i][j] * a[i][j]
                               for i in range(3) for j in range(3))
            frob2 = sum(a[i][j] ** 2 for i in range(3) for j in range(3))
            assert contraction * contraction <= pnorm2 * frob2
            checked += 1
    print(f"PASS: {len(vectors)} exact rational projector directions")
    print(f"PASS: {checked} exact rational Frobenius contraction bounds")
    print("PASS: rank-one projector Frobenius norm is exactly one")


if __name__ == "__main__":
    main()

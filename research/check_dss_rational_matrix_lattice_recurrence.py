#!/usr/bin/env python3
"""Exact integer-frequency regression for rational DSS lattice maps A=N/d."""
from math import gcd


def transpose_matvec(n, v):
    return tuple(sum(n[i][j] * v[i] for i in range(3)) for j in range(3))


def det3(a):
    return (
        a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
    )


def energy(coeffs):
    return sum(a * a + b * b for a, b in coeffs.values())


def run():
    matrices = [
        (2, ((2, 0, 0), (0, 2, 0), (0, 0, 2))),
        (3, ((2, 0, 0), (0, 3, 0), (0, 0, 4))),
        (25, ((6, -8, 0), (8, 6, 0), (0, 0, 10))),
        (7, ((4, -3, 0), (3, 4, 0), (0, 0, 7))),
        (5, ((3, 0, 1), (0, 4, 0), (0, 0, 2))),
    ]
    modes = [(0, 0, 0), (1, 0, 0), (-2, 1, 0), (0, 1, -1), (2, -1, 1)]
    coeff_values = [(3, 0), (1, 2), (2, -1), (0, 4), (-2, 2)]
    checks = 0
    for d, n in matrices:
        assert d > 0 and det3(n) != 0
        assert gcd(d, *[abs(x) for row in n for x in row]) >= 1
        base = {tuple(d * k for k in m): c for m, c in zip(modes, coeff_values)}
        pulled = {}
        for mode, coeff in base.items():
            target = transpose_matvec(n, tuple(k // d for k in mode))
            assert all(isinstance(x, int) for x in target)
            assert target not in pulled, "invertibility must prevent mode collisions"
            pulled[target] = coeff
        assert energy(base) == energy(pulled)
        checks += len(base)
    print(f"PASS: {checks} exact rational-matrix Fourier mode checks")
    print("LIMIT: finite Fourier bookkeeping only; lattice and PDE hypotheses remain analytic")


if __name__ == "__main__":
    run()

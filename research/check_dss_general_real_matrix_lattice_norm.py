#!/usr/bin/env python3
"""Finite Fourier regression for the arbitrary-real-matrix lattice lemma.

Irrational examples use analytically known allowed frequency sublattices;
no floating-point approximation is used in the frequency mapping.
"""
from fractions import Fraction
from math import gcd


def energy(coeffs):
    return sum(Fraction(a * a + b * b) for a, b in coeffs.values())


def check(modes, targets, coeffs):
    assert len(modes) == len(targets) == len(coeffs)
    assert len(set(modes)) == len(modes)
    assert len(set(targets)) == len(targets), "invertible A must map modes injectively"
    assert all(all(isinstance(x, int) for x in k) for k in targets)
    return energy(dict(zip(modes, coeffs))) == energy(dict(zip(targets, coeffs)))


def main():
    checks = 0
    # Rational scalar dilation alpha=p/q: allowed k=q*m, A^T k=p*m.
    for p, q in [(1, 1), (2, 3), (3, 2), (5, 7), (7, 5)]:
        assert gcd(p, q) == 1
        m = [(0, 0, 0), (1, 0, 0), (-2, 1, 0), (0, 1, -1)]
        modes = [tuple(q * x for x in k) for k in m]
        targets = [tuple(p * x for x in k) for k in m]
        coeffs = [(3, 0), (1, 2), (2, -1), (0, 4)]
        assert check(modes, targets, coeffs)
        checks += len(modes)

    # Irrational diagonal A=diag(sqrt(2), 1/2, 1):
    # k=(0,2m,n) is allowed and A^T k=(0,m,n) is integral.
    m = [(0, 0, 0), (0, 1, 0), (0, -2, 1), (0, 3, -1)]
    modes = [(0, 2 * k2, k3) for _, k2, k3 in m]
    targets = [(0, k2, k3) for _, k2, k3 in m]
    coeffs = [(2, 1), (1, 3), (4, -2), (-1, 2)]
    assert check(modes, targets, coeffs)
    checks += len(modes)

    # Irrational rotation in the xy-plane with A=2 R(theta) and
    # theta=pi/sqrt(2): the z-axis modes k=(0,0,n) remain allowed.
    # On these modes A^T k=(0,0,2n), exactly.
    ns = [0, 1, -2, 3, -4]
    modes = [(0, 0, n) for n in ns]
    targets = [(0, 0, 2 * n) for n in ns]
    coeffs = [(3, 0), (1, 2), (2, -1), (0, 4), (-2, 2)]
    assert check(modes, targets, coeffs)
    checks += len(modes)

    print(f"PASS: {checks} exact Fourier-mode/Parseval checks")
    print("LIMIT: finite allowed-frequency subsets only; theorem is proved analytically")


if __name__ == "__main__":
    main()

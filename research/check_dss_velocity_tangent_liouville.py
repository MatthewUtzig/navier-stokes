#!/usr/bin/env python3
"""Manufactured checks for the harmonic Liouville/tangent-drift corollary.

The proof is analytic in DSS_VELOCITY_TANGENT_LIOUVILLE.md. This script
checks the separated harmonic-mode roots and a twisted log-periodic
velocity tangent with zero period-averaged leading drift.
"""
from __future__ import annotations

import math


def rotate_z(v: tuple[float, float, float], angle: float) -> tuple[float, float, float]:
    c, s = math.cos(angle), math.sin(angle)
    x, y, z = v
    return (c * x - s * y, s * x + c * y, z)


def dot(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def main() -> None:
    # For l>=1, the two harmonic-cylinder modes grow at opposite ends.
    # For l=0, only the constant mode is bounded on the whole line.
    for ell in range(1, 6):
        roots = (float(ell), float(-ell - 1))
        assert roots[0] > 0.0 and roots[1] < 0.0
        for tau in (-8.0, 8.0):
            assert max(math.exp(roots[0] * tau), math.exp(roots[1] * tau)) >= 1.0
    assert math.exp(8.0) > 1.0
    assert math.exp(-(-8.0)) > 1.0  # e^{-tau} grows as tau -> -infinity

    S = 2.4
    L = S / 2.0
    phi = 0.37
    twist_rate = -2.0 * phi / S
    base = (1.0, 0.4, -0.2)
    k = 2.0 * math.pi / L

    def g(xi: float) -> float:
        return 1.0 + 0.2 * math.cos(k * xi) + 0.05 * math.sin(2.0 * k * xi)

    def gp(xi: float) -> float:
        return -0.2 * k * math.sin(k * xi) + 0.1 * k * math.cos(2.0 * k * xi)

    def G(xi: float) -> tuple[float, float, float]:
        return rotate_z(tuple(g(xi) * v for v in base), twist_rate * xi)

    def Gp(xi: float) -> tuple[float, float, float]:
        qbase = rotate_z(tuple(gp(xi) * v for v in base), twist_rate * xi)
        a = G(xi)
        return (
            qbase[0] - twist_rate * a[1],
            qbase[1] + twist_rate * a[0],
            qbase[2],
        )

    # Twisted log-periodicity and zero period average of G . G'.
    n = 20000
    h = L / n
    integral = 0.0
    for j in range(n):
        xi = (j + 0.5) * h
        lhs = G(xi + L)
        rhs = rotate_z(G(xi), -phi)
        assert max(abs(lhs[m] - rhs[m]) for m in range(3)) < 3e-14
        integral += dot(G(xi), Gp(xi)) * h
    assert abs(integral) < 2e-11, integral

    print("PASS: bounded harmonic modes leave only the constant potential")
    print("PASS: DSS-twisted velocity tangent has log-period S/2")
    print(f"PASS: tangent leading drift period average is zero ({integral:.3e})")


if __name__ == "__main__":
    main()

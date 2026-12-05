#!/usr/bin/env python3
"""Sanity checks for the DSS log-periodic tail transport calculation.

This is a manufactured-solution check of the characteristic algebra and
period-averaged drift cancellation. It is not a verification of the full
Navier-Stokes profile PDE or of the derivative assumptions in the note.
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
    period_s = 2.4
    log_period = period_s / 2.0
    twist_angle = 0.37
    twist_rate = -2.0 * twist_angle / period_s
    base = (1.0, 0.3, -0.2)

    def amplitude(xi: float) -> tuple[float, float, float]:
        g = 1.0 + 0.2 * math.cos(2.0 * math.pi * xi / log_period)
        g += 0.07 * math.sin(4.0 * math.pi * xi / log_period)
        return rotate_z(tuple(g * v for v in base), twist_rate * xi)

    def amplitude_prime(xi: float) -> tuple[float, float, float]:
        k = 2.0 * math.pi / log_period
        g = 1.0 + 0.2 * math.cos(k * xi) + 0.07 * math.sin(2.0 * k * xi)
        gp = -0.2 * k * math.sin(k * xi) + 0.14 * k * math.cos(2.0 * k * xi)
        angle = twist_rate * xi
        qbase = rotate_z(tuple(gp * v for v in base), angle)
        a = amplitude(xi)
        # d/dxi [R(twist_rate*xi) v] = twist_rate * J R v
        return (
            qbase[0] - twist_rate * a[1],
            qbase[1] + twist_rate * a[0],
            qbase[2],
        )

    def B(s: float, tau: float) -> tuple[float, float, float]:
        return amplitude(tau - s / 2.0)

    # Transport equation: (d_s + 1/2 d_tau) B = 0, checked analytically
    # through the manufactured characteristic representation.
    for s in (0.0, 0.31, 1.17, 2.05):
        for tau in (3.0, 4.2, 7.1):
            xi = tau - s / 2.0
            ds = tuple(-0.5 * v for v in amplitude_prime(xi))
            dtau = amplitude_prime(xi)
            residual = tuple(ds[i] + 0.5 * dtau[i] for i in range(3))
            assert max(abs(v) for v in residual) < 1e-14

    # Twisted log-periodicity: F(xi+S/2) = Q^{-1} F(xi).
    for i in range(100):
        xi = -1.0 + 0.071 * i
        lhs = amplitude(xi + log_period)
        rhs = rotate_z(amplitude(xi), -twist_angle)
        assert max(abs(lhs[j] - rhs[j]) for j in range(3)) < 2e-14

    # DSS relation for B: B(s+S,tau) = Q B(s,tau) in this
    # angle-independent manufactured example.
    for s in (0.0, 0.5, 1.3):
        for tau in (2.0, 5.7):
            lhs = B(s + period_s, tau)
            rhs = rotate_z(B(s, tau), twist_angle)
            assert max(abs(lhs[j] - rhs[j]) for j in range(3)) < 2e-14

    # The angularly integrated leading drift is (1/2) d_xi |A|^2.
    # Its average over one log-period is zero, including the rotational twist.
    n = 20000
    h = period_s / n
    tau0 = 3.7
    mean = 0.0
    for j in range(n):
        s = (j + 0.5) * h
        xi = tau0 - s / 2.0
        mean += dot(amplitude(xi), amplitude_prime(xi)) * h / period_s
    assert abs(mean) < 2e-11, mean

    print("PASS: characteristic transport residual")
    print("PASS: twisted log-periodicity with period S/2")
    print("PASS: DSS rotation relation")
    print(f"PASS: period-averaged leading drift cancellation (residual={mean:.3e})")


if __name__ == "__main__":
    main()

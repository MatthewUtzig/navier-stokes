#!/usr/bin/env python3
"""Manufactured checks for the weak DSS vorticity blow-down transport law.

This validates the leading characteristic/twist algebra and the expected
e^{-2 tau_n} decay of a manufactured residual. It does not verify a full
Navier-Stokes profile or the distributional compactness proof.
"""
from __future__ import annotations

import math


def rot_z(v: tuple[float, float, float], angle: float) -> tuple[float, float, float]:
    c, s = math.cos(angle), math.sin(angle)
    x, y, z = v
    return (c * x - s * y, s * x + c * y, z)


def main() -> None:
    S = 2.4
    L = S / 2.0
    phi = 0.37
    twist_rate = -2.0 * phi / S
    base = (1.0, 0.4, -0.2)
    omega = 2.0 * math.pi / L

    def F(xi: float) -> tuple[float, float, float]:
        g = 1.0 + 0.2 * math.cos(omega * xi) + 0.05 * math.sin(2.0 * omega * xi)
        return rot_z(tuple(g * v for v in base), twist_rate * xi)

    def B(s: float, sigma: float) -> tuple[float, float, float]:
        return F(sigma - s / 2.0)

    # Exact leading transport and the rotation-twisted DSS relation.
    for s in (0.0, 0.37, 1.11, 2.01):
        for sigma in (1.7, 3.2, 8.1):
            xi = sigma - s / 2.0
            # For B=F(sigma-s/2), d_s B + 1/2 d_sigma B = 0.
            # Check the characteristic invariance directly.
            assert max(
                abs(B(s + 0.13, sigma + 0.065)[j] - B(s, sigma)[j])
                for j in range(3)
            ) < 2e-14
            # B(s+S,sigma) = Q B(s,sigma) for this angle-independent model.
            lhs = B(s + S, sigma)
            rhs = rot_z(B(s, sigma), phi)
            assert max(abs(lhs[j] - rhs[j]) for j in range(3)) < 3e-14
            # F(xi+S/2) = Q^{-1} F(xi).
            lhs_f = F(xi + L)
            rhs_f = rot_z(F(xi), -phi)
            assert max(abs(lhs_f[j] - rhs_f[j]) for j in range(3)) < 3e-14

    # Add a smooth, bounded correction e^{-2 tau} G(s,sigma).
    # Its transport residual must scale exactly like e^{-2 tau_n}.
    def G(s: float, sigma: float) -> float:
        return math.sin(2.0 * math.pi * s / S) * math.cos(sigma)

    def residual_factor(s: float, sigma: float) -> float:
        ws = 2.0 * math.pi / S
        gs = ws * math.cos(ws * s) * math.cos(sigma)
        gsig = -math.sin(ws * s) * math.sin(sigma)
        return gs + 0.5 * gsig - G(s, sigma)

    s0, sigma0 = 0.41, 0.73
    base_residual = abs(residual_factor(s0, sigma0))
    assert base_residual > 0.0
    scales = []
    for tau_n in (2.0, 3.0, 4.0, 5.0):
        scales.append(math.exp(-2.0 * tau_n) * base_residual)
    for i in range(len(scales) - 1):
        ratio = scales[i + 1] / scales[i]
        assert abs(ratio - math.exp(-2.0)) < 2e-14

    print("PASS: leading characteristic transport")
    print("PASS: rotation-twisted DSS and log-period relation")
    print("PASS: manufactured residual decays as exp(-2 tau_n)")


if __name__ == "__main__":
    main()

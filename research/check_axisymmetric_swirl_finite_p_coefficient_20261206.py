#!/usr/bin/env python3
"""Numerically regression-test the finite-p transport integration-by-parts factor.

This is a one-dimensional periodic reduction of the divergence identity, not a
Navier--Stokes simulation or a proof of regularity/blow-up.
"""
import math

N = 1 << 15
dx = 2.0 * math.pi / N
tol = 2e-11

for p in (2, 3, 4, 5, 8, 16):
    lhs = 0.0
    rhs_correct = 0.0
    rhs_old = 0.0
    diffusion_left = 0.0
    diffusion_right = 0.0
    for j in range(N):
        x = (j + 0.5) * dx
        s, c = math.sin(x), math.cos(x)
        xi = 2.0 + s
        V = c
        divV = -s
        dxi = c
        # div(V xi) = V' xi + V xi'
        div_V_xi = divV * xi + V * dxi
        lhs += xi ** (p - 1) * div_V_xi * dx
        rhs_correct += ((p - 1.0) / p) * divV * xi**p * dx
        rhs_old += (1.0 / p) * divV * xi**p * dx
        # Chain rule identity for the diffusion integrand.
        grad_power = (p / 2.0) * xi ** (p / 2.0 - 1.0) * dxi
        diffusion_left += grad_power**2 * dx
        diffusion_right += (p*p/4.0) * xi ** (p - 2.0) * dxi**2 * dx
    err = abs(lhs - rhs_correct) / max(1.0, abs(lhs))
    assert err < tol, (p, lhs, rhs_correct, err)
    diffusion_err = abs(diffusion_left - diffusion_right) / max(1.0, abs(diffusion_left))
    assert diffusion_err < tol, (p, diffusion_left, diffusion_right, diffusion_err)
    # This profile has nonzero integral of divV * xi^p, so the old 1/p
    # coefficient is demonstrably not the integration-by-parts identity.
    if p > 2:
        assert abs(lhs - rhs_old) > 1e-5, (p, lhs, rhs_old)
    print(f"p={p:2d}: transport relative error={err:.3e}; diffusion chain rule=OK")

print("PASS: corrected (p-1)/p transport factor; old 1/p factor rejected.")

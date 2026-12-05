#!/usr/bin/env python3
"""Exploratory shooting/collocation estimate for the sharp 3D L^3 GN constant.

Requires NumPy and SciPy. This is deliberately NOT an interval proof:
the finite-radius Robin boundary condition and all integrations are
floating-point. Do not use its output as a certified inequality constant.
"""
from math import pi, sqrt
import numpy as np
from scipy.integrate import quad, solve_bvp, solve_ivp
from scipy.optimize import brentq

RADIUS = 15.0
SHOOT_EPS = 1.0e-7
BVP_EPS = 1.0e-5


def shooting_solution(q0, radius=RADIUS):
    """Integrate Q'' + 2 Q'/r = Q - Q^2 from its regular origin series."""
    c2 = (q0 - q0 * q0) / 6.0
    y0 = (q0 + c2 * SHOOT_EPS**2, 2.0 * c2 * SHOOT_EPS)

    def rhs(r, y):
        q, qp = y
        return (qp, q - q * q - 2.0 * qp / r)

    sol = solve_ivp(
        rhs,
        (SHOOT_EPS, radius),
        y0,
        method="DOP853",
        rtol=2.0e-13,
        atol=2.0e-15,
        max_step=1.0e-2,
        dense_output=True,
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    q_r, qp_r = sol.y[:, -1]
    # Leading decaying asymptotic Q(r) ~ c exp(-r)/r.
    residual = qp_r + (1.0 + 1.0 / radius) * q_r
    return residual, sol


def radial_integrals(dense_solution, eps, radius):
    """Return 4 pi integrals of |Q'|^2, Q^2, and Q^3 on [eps, radius]."""

    def integrate(power, derivative=False):
        def integrand(r):
            values = dense_solution(r)
            value = values[1] if derivative else values[0]
            return 4.0 * pi * r * r * value**power
        return quad(integrand, eps, radius, epsabs=1e-12,
                    epsrel=1e-11, limit=500)[0]

    return integrate(2, derivative=True), integrate(2), integrate(3)


def shooting_estimate(radius=RADIUS):
    q0 = brentq(
        lambda q: shooting_solution(q, radius)[0],
        4.19,
        4.195,
        xtol=1e-12,
        rtol=1e-13,
    )
    _, sol = shooting_solution(q0, radius)
    a, b, c = radial_integrals(sol.sol, SHOOT_EPS, radius)
    return q0, a, b, c, sol


def collocation_estimate(radius=RADIUS):
    eps = BVP_EPS
    grid = np.linspace(eps, radius, 800)
    q_guess = 4.2 * np.exp(-grid) / (1.0 + grid / 2.0)
    qp_guess = np.gradient(q_guess, grid)

    def ode(r, y):
        q, qp = y
        return np.vstack((qp, q - q * q - 2.0 * qp / r))

    def boundary(ya, yb):
        q0 = ya[0]
        origin_series = (q0 - q0 * q0) * eps / 3.0
        far_field_robin = yb[1] + (1.0 + 1.0 / radius) * yb[0]
        return np.array((ya[1] - origin_series, far_field_robin))

    sol = solve_bvp(
        ode,
        boundary,
        grid,
        np.vstack((q_guess, qp_guess)),
        tol=2.0e-8,
        max_nodes=20000,
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    a, b, c = radial_integrals(sol.sol, eps, radius)
    return sol.y[0, 0], a, b, c, sol


def main():
    print("Radius sensitivity of the finite-R Robin shooting:")
    for radius in (8.0, 10.0, 12.0, 15.0):
        q0_r, a_r, b_r, c_r, _ = shooting_estimate(radius)
        print("R=%4.1f  q(0)=%.10f  A=%.10f  B=%.10f  C=%.10f"
              % (radius, q0_r, a_r, b_r, c_r))

    q0_s, a_s, b_s, c_s, _ = shooting_estimate()
    q0_b, a_b, b_b, c_b, _ = collocation_estimate()

    # Pohozaev predicts A_Q = B_Q and C_Q = 2 A_Q.
    c_gn_cubed = 2.0 / sqrt(a_s)
    c_gn_cubed_direct = c_s / (a_s ** 0.75 * b_s ** 0.75)
    c_gn = c_gn_cubed ** (1.0 / 3.0)
    kappa_opt = 3.0 * sqrt(3.0) / c_gn_cubed
    kappa_sobolev = 3.0 ** (9.0 / 4.0) * pi / 2.0

    print("Finite-radius Robin shooting / collocation; R =", RADIUS)
    print("shooting:   q(0)=%.10f  A=%.10f  B=%.10f  C=%.10f"
          % (q0_s, a_s, b_s, c_s))
    print("collocation:q(0)=%.10f  A=%.10f  B=%.10f  C=%.10f"
          % (q0_b, a_b, b_b, c_b))
    print("Pohozaev residuals (shooting): |A-B|/A=%.3e  |C-2A|/C=%.3e"
          % (abs(a_s - b_s) / a_s, abs(c_s - 2.0 * a_s) / c_s))
    print("C_GN^3 formula ~= %.10f; direct integral ~= %.10f; C_GN ~= %.10f"
          % (c_gn_cubed, c_gn_cubed_direct, c_gn))
    print("optimal-threshold coefficient ~= %.10f" % kappa_opt)
    print("Sobolev-interpolation coefficient = %.10f" % kappa_sobolev)
    print("coefficient ratio ~= %.6f" % (kappa_opt / kappa_sobolev))
    print("nu^(3/4) threshold coefficient ~= %.10f"
          % (kappa_opt * (4.0 / 3.0) ** 0.75))
    print("method agreement: |q0_s-q0_b|=%.3e, |A_s-A_b|=%.3e"
          % (abs(q0_s - q0_b), abs(a_s - a_b)))
    print("STATUS: exploratory floating-point estimate only; no interval certificate.")


if __name__ == "__main__":
    main()

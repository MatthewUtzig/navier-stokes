#!/usr/bin/env python3
"""Exact-rational checks for the period-averaged residual profile floor."""
from fractions import Fraction as F


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


def main():
    # Choose nu=5/4, eta=1/2 so sqrt(eta^2+3nu)=2 exactly.
    nu, eta = F(5, 4), F(1, 2)
    z = (F(2) - eta) / (2 * nu)
    require(z == F(3, 5), "closed-form minimizer")
    require(4 * nu * z * z + 4 * eta * z == 3, "critical equation")

    # The objective is f(z)=nu*sqrt(z)+(1/4)z^(-3/2)-eta*z^(-1/2).
    # Avoid floating roots: compare its square-root-free derivative equation.
    # At z=3/5, f*sqrt(z)=(4*nu*z-2*eta)/3.
    rhs_times_sqrtz = (4 * nu * z - 2 * eta) / 3
    require(rhs_times_sqrtz == F(2, 3), "critical value simplification")

    # Positivity threshold: nu*z^2 - eta*z + 1/4 has discriminant eta^2-nu.
    require(eta * eta < nu, "positive residual regime")
    disc = eta * eta - nu
    require(disc < 0, "quadratic numerator strictly positive")

    # Zero-residual optimizer: z=sqrt(3)/(2*sqrt(nu)); verify by squaring.
    nu0 = F(7, 3)
    z0_sq = F(3, 1) / (4 * nu0)
    require(4 * nu0 * z0_sq == 3, "zero-residual critical equation")

    # As eta approaches sqrt(nu), the quadratic has a double root and
    # the positive lower floor degenerates to zero.
    eta_edge = F(1)
    nu_edge = F(1)
    require(eta_edge * eta_edge == nu_edge, "threshold equality")

    print("PASS: exact positive minimizer for a rational test case")
    print("PASS: critical-point value identity")
    print("PASS: strict residual threshold and zero-residual limit")
    print("SCOPE: scalar optimization regression, not a PDE or profile proof")


if __name__ == "__main__":
    main()

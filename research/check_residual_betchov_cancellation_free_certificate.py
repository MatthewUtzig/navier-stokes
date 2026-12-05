#!/usr/bin/env python3
"""Exact-rational regression for the cancellation-free residual Betchov floor."""

from fractions import Fraction as F


def require(ok: bool, message: str) -> None:
    if not ok:
        raise AssertionError(message)


def check_rationalization(nu: F, eta: F, s: F) -> F:
    require(nu > 0, "positive viscosity")
    require(eta >= 0 and eta * eta <= nu, "residual ratio in closed threshold interval")
    require(s * s == eta * eta + 3 * nu, "exact square-root witness")

    direct = s**3 + eta**3 - 9 * nu * eta
    denominator = s**3 + eta * (9 * nu - eta**2)
    require(denominator > 0, "positive rationalized denominator")
    rationalized = 27 * nu * (nu - eta**2) ** 2 / denominator
    require(direct == rationalized, "difference-of-squares rationalization")
    require(direct >= 0, "nonnegative floor expression")

    if eta * eta < nu:
        d_nu = F(9, 2) * (s - 2 * eta)
        d_eta_over_three = eta * s + eta**2 - 3 * nu
        require(d_nu > 0, "F increases with viscosity")
        require(d_eta_over_three < 0, "F decreases with residual ratio")
        sign_witness = (3 * nu - eta**2) ** 2 - eta**2 * s**2
        require(sign_witness == 9 * nu * (nu - eta**2), "monotonicity square identity")
        require(sign_witness > 0, "strict residual-regime monotonicity witness")
    else:
        require(direct == 0, "threshold floor vanishes")
    return direct


def main() -> None:
    # Rational square-root witnesses spanning the strict regime and endpoints.
    cases = [
        (F(5, 4), F(1, 2), F(2), F(5, 2)),
        (F(8, 3), F(1), F(3), F(4)),
        (F(7), F(2), F(5), F(7)),
        (F(3), F(0), F(3), F(27)),
        (F(5), F(1), F(4), F(20)),
        (F(1), F(1), F(2), F(0)),
    ]
    for nu, eta, s, expected in cases:
        require(check_rationalization(nu, eta, s) == expected, "sample exact value")

    # nu=1, eta=1/4 gives rational rho, D(rho), and dimensionless floor.
    nu, eta, s = F(1), F(1, 4), F(7, 4)
    value = check_rationalization(nu, eta, s)
    rho = eta
    d_rho = s**3 + rho * (9 - rho**2)
    require(value == 27 * (1 - rho**2) ** 2 / d_rho, "dimensionless rationalization")
    lower_squared = F(27, 16) * (1 - rho**2) ** 2
    require(value >= lower_squared, "simple conservative lower bound")
    require(value**2 <= 27 * (1 - rho**2) ** 4, "dimensionless upper bound")

    # A strict point very close to eta^2=nu tests the cancellation-free form.
    a = F(101, 100)
    b = F(3) / a
    s_near = (a + b) / 2
    eta_near = (b - a) / 2
    near = check_rationalization(F(1), eta_near, s_near)
    require(0 < near < F(1, 100), "near-threshold floor remains positive and small")

    # At zero residual, F^2 = 27 nu^3, equivalent to the exact 3^(3/4) scale.
    nu0, eta0, s0 = F(3), F(0), F(3)
    zero = check_rationalization(nu0, eta0, s0)
    require(zero * zero == 27 * nu0**3, "zero-residual normalization")

    print("PASS: exact rationalization for six strict/endpoint cases")
    print("PASS: viscosity/residual monotonicity sign identities")
    print("PASS: dimensionless form and conservative residual bound")
    print("PASS: near-threshold cancellation-free evaluation")
    print("PASS: zero-residual and threshold limits")
    print("SCOPE: algebraic regression only; no interval verifier or PDE proof")


if __name__ == "__main__":
    main()

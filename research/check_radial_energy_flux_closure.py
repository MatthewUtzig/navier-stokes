#!/usr/bin/env python3
"""Exact-rational regression for DSS radial energy-flux and finite-part signs.

This checker verifies algebraic identities and tail exponents only. It does not
verify a profile, a pressure estimate, or a numerical continuum certificate.
"""

from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check_local_energy_identity() -> None:
    # Exact period-integrated identity:
    # E(R) = R*S(R) + 4*nu*G(R) + remainder(R).
    for radius in (F(2), F(7), F(100)):
        for s in (F(1, 3), F(2), F(9, 5)):
            for nu in (F(1), F(3, 2)):
                for g in (F(0), F(2, 7), F(11, 3)):
                    for rem in (F(-2, 5), F(0), F(7, 4)):
                        energy = radius * s + 4 * nu * g + rem
                        recovered = (energy - 4 * nu * g - rem) / radius
                        require(recovered == s,
                                "local energy identity has wrong diffusion sign")


def check_finite_part_and_trace() -> None:
    # G(R)=G_inf-gamma/R, Remainder(R)=rho/R,
    # E(R)=L*R+4*nu*G_inf+eta/R.
    for nu, g_inf, c_g, c_r, limit in (
        (F(1), F(3, 2), F(1, 5), F(2, 5), F(2)),
        (F(2, 3), F(7, 4), F(1, 7), F(3, 8), F(5, 4)),
        (F(1), F(1), F(0), F(1, 3), F(0)),
    ):
        c_fp = 2 * nu * c_g + c_r / 2
        c_trace = 6 * nu * c_g + F(3, 2) * c_r
        for radius in (F(2), F(5), F(11), F(100)):
            for eta in (-c_fp, F(0), c_fp):
                for gamma in (F(0), c_g):
                    for rho in (-c_r, F(0), c_r):
                        energy = limit * radius + 4 * nu * g_inf + eta / radius
                        gradient_energy = g_inf - gamma / radius
                        remainder = rho / radius
                        require(gradient_energy >= 0,
                                "synthetic gradient energy must be nonnegative")
                        recovered_trace = (
                            energy - 4 * nu * gradient_energy - remainder
                        ) / radius
                        expected_trace = (
                            limit + (eta + 4 * nu * gamma - rho) / radius**2
                        )
                        require(recovered_trace == expected_trace,
                                "spherical trace decomposition mismatch")
                        require(
                            abs(energy - limit * radius - 4 * nu * g_inf)
                            <= c_fp / radius,
                            "finite-part coefficient/sign mismatch",
                        )
                        require(
                            abs(recovered_trace - limit)
                            <= c_trace / radius**2,
                            "spherical-trace coefficient mismatch",
                        )

        if limit > 0:
            radius = F(1)
            while radius**2 * limit < 2 * c_trace:
                radius += 1
            for eta in (-c_fp, F(0), c_fp):
                for gamma in (F(0), c_g):
                    for rho in (-c_r, F(0), c_r):
                        energy = limit * radius + 4 * nu * g_inf + eta / radius
                        gradient_energy = g_inf - gamma / radius
                        remainder = rho / radius
                        trace = (
                            energy - 4 * nu * gradient_energy - remainder
                        ) / radius
                        require(trace >= limit / 2,
                                "large-radius every-sphere trace bound failed")


def check_shell_average_and_cutoff_limit() -> None:
    # In log radius tau, x=e^{-tau}=1/R. If Kbar=k*x and
    # N'=-4*x*Kbar' + d*x^2, then N'=(4*k+d)*x^2 and
    # N=L-(2*k+d/2)*x^2 is an exact primitive.
    for limit, k, d, radius in (
        (F(0), F(1, 5), F(-1), F(20)),
        (F(3, 7), F(-2, 9), F(1, 4), F(13)),
        (F(5, 4), F(1, 8), F(-2, 3), F(100)),
    ):
        x = 1 / radius
        kbar = k * x
        kbar_prime_tau = -k * x
        n = limit - (2 * k + d / 2) * x**2
        n_prime_tau = (4 * k + d) * x**2
        rhs = -4 * x * kbar_prime_tau + d * x**2
        require(n_prime_tau == rhs,
                "period-averaged shell equation primitive mismatch")
        require(n - limit == -(2 * k + d / 2) / radius**2,
                "N(tau)-L must be O(R^-2)")

        # Correct finite part implies E-R*N -> 4*nu*G_inf.
        nu = F(2, 3)
        g_inf = F(7, 5)
        eta = F(1, 6)
        energy = limit * radius + 4 * nu * g_inf + eta / radius
        cutoff_renormalized = energy - radius * n
        expected = 4 * nu * g_inf + (
            eta + 2 * k + d / 2
        ) / radius
        require(cutoff_renormalized == expected,
                "cutoff-independent renormalized-energy identity mismatch")
        require(
            cutoff_renormalized - 4 * nu * g_inf
            == (eta + 2 * k + d / 2) / radius,
            "cutoff limit must converge to +4*nu*G_inf",
        )


def check_zero_trace_sign_regression() -> None:
    # L=0 is compatible with E(R)->+4*nu*G_inf >= 0.
    nu = F(1)
    g_inf = F(3, 2)
    energy_limit = 4 * nu * g_inf
    require(energy_limit == 6, "wrong zero-trace finite-part constant")
    require(energy_limit >= 0,
            "zero trace must not imply negative limiting energy")
    # This prevents the false inference G_inf=0 from E(R)>=0.


def main() -> None:
    check_local_energy_identity()
    check_finite_part_and_trace()
    check_shell_average_and_cutoff_limit()
    check_zero_trace_sign_regression()
    print("PASS: radial energy identity, corrected finite part, shell average")


if __name__ == "__main__":
    main()

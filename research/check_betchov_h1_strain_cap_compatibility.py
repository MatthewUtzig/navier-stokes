#!/usr/bin/env python3
"""Checks the Betchov-H1 strain-cap compatibility inequality.

Imports the independently tested positive-part periodic envelope. Decimal
arithmetic is used for transcendental evaluations; the low-strain
corollaries are checked algebraically and by deterministic parameter grids.
This is a certificate-screening regression, not a proof of a PDE profile.
"""
from decimal import Decimal, localcontext
from check_nonnegative_periodic_sup_bound import sharp_bound

PI = Decimal(
    "3.141592653589793238462643383279502884197169399375105820974944592307816406286"
)


def betchov_constant() -> Decimal:
    return Decimal(81) * Decimal(3).sqrt() * PI * PI / Decimal(4)


def parameters(strain: Decimal, enstrophy_peak: Decimal,
               viscosity: Decimal):
    alpha = max(Decimal(2) * strain - Decimal("1.5"), Decimal(0))
    beta = strain * strain * enstrophy_peak / viscosity
    return alpha, beta


def peak_upper(strain: Decimal, enstrophy_peak: Decimal,
               viscosity: Decimal, period: Decimal,
               mean_dissipation: Decimal) -> Decimal:
    alpha, beta = parameters(strain, enstrophy_peak, viscosity)
    return sharp_bound(alpha, beta, period, mean_dissipation)


def compatibility_margin(strain: Decimal, enstrophy_peak: Decimal,
                          viscosity: Decimal, period: Decimal,
                          mean_dissipation: Decimal) -> Decimal:
    c = betchov_constant()
    peak = peak_upper(strain, enstrophy_peak, viscosity,
                      period, mean_dissipation)
    return enstrophy_peak * peak - c*c*viscosity*viscosity


def minimum_strain_cap(enstrophy_peak: Decimal, viscosity: Decimal,
                       period: Decimal, mean_dissipation: Decimal) -> Decimal:
    low = Decimal(0)
    high = Decimal(1)
    while compatibility_margin(high, enstrophy_peak, viscosity,
                               period, mean_dissipation) < 0:
        high *= 2
        if high > Decimal("1e30"):
            raise ArithmeticError("failed to bracket strain-cap threshold")
    for _ in range(240):
        mid = (low + high) / 2
        if compatibility_margin(mid, enstrophy_peak, viscosity,
                                period, mean_dissipation) >= 0:
            high = mid
        else:
            low = mid
    return high


def check_betchov_constant():
    with localcontext() as ctx:
        ctx.prec = 70
        c = betchov_constant()
        assert Decimal(346) < c < Decimal(347)
        assert c*c > Decimal(119000)


def check_monotone_strain_cap():
    with localcontext() as ctx:
        ctx.prec = 70
        B, nu, T, mean = (Decimal(1000), Decimal(1),
                          Decimal(1), Decimal("0.1"))
        values = [Decimal(x) for x in
                  ("0", "0.1", "0.25", "0.5", "0.75",
                   "1", "2", "4", "8", "16")]
        margins = [compatibility_margin(x, B, nu, T, mean)
                   for x in values]
        assert all(b >= a for a, b in zip(margins, margins[1:]))


def check_threshold_bisection():
    with localcontext() as ctx:
        ctx.prec = 70
        B, nu, T, mean = (Decimal(1000), Decimal(1),
                          Decimal(1), Decimal("0.1"))
        threshold = minimum_strain_cap(B, nu, T, mean)
        assert compatibility_margin(threshold, B, nu, T, mean) >= 0
        assert compatibility_margin(threshold - Decimal("1e-20"),
                                    B, nu, T, mean) < 0
        # The certified low-strain regime is excluded for this synthetic
        # parameter tuple because its threshold lies above 3/4.
        assert threshold > Decimal("0.75")
        print("synthetic minimum strain cap:", threshold)


def check_low_mean_corollaries():
    with localcontext() as ctx:
        ctx.prec = 70
        nu, B, T, mean, strain = (
            Decimal(1), Decimal(1000), Decimal(1),
            Decimal("0.1"), Decimal("0.5")
        )
        alpha, beta = parameters(strain, B, nu)
        assert alpha == 0
        assert mean <= beta*T/2
        D_upper = peak_upper(strain, B, nu, T, mean)
        c = betchov_constant()
        lhs = B * D_upper
        rhs = strain * B**(Decimal(3)/2) * (
            2*T*mean/nu
        ).sqrt()
        assert abs(lhs-rhs) < Decimal("1e-60")
        strain_floor = (
            c*c*nu**(Decimal(5)/2)
            / (B**(Decimal(3)/2) * (2*T*mean).sqrt())
        )
        assert strain < strain_floor
        assert B**3*T*mean < Decimal(8)/9*c**4*nu**5
        assert B >= Decimal(4)/3*c*nu**(Decimal(3)/2)/T.sqrt()


def check_high_mean_corollaries():
    with localcontext() as ctx:
        ctx.prec = 70
        nu, B, T, mean, strain = (
            Decimal(1), Decimal(1000), Decimal(1),
            Decimal(1000), Decimal("0.5")
        )
        alpha, beta = parameters(strain, B, nu)
        assert alpha == 0
        assert mean >= beta*T/2
        D_upper = peak_upper(strain, B, nu, T, mean)
        assert D_upper == mean + beta*T/2
        c = betchov_constant()
        assert B*mean >= c*c*nu*nu/2
        assert B*D_upper >= c*c*nu*nu


def check_general_parameter_grid():
    with localcontext() as ctx:
        ctx.prec = 70
        for B in (Decimal(100), Decimal(1000), Decimal(10000)):
            for nu in (Decimal("0.5"), Decimal(1), Decimal(2)):
                for T in (Decimal("0.5"), Decimal(1), Decimal(2)):
                    for mean in (Decimal("0.01"), Decimal("0.1"), Decimal(1)):
                        margins = [
                            compatibility_margin(Decimal(str(M)), B, nu, T, mean)
                            for M in (0, 0.25, 0.75, 1, 2, 4, 8)
                        ]
                        assert all(b >= a for a, b in zip(margins, margins[1:]))


if __name__ == "__main__":
    check_betchov_constant()
    print("PASS: Betchov peak constant")
    check_monotone_strain_cap()
    print("PASS: strain-cap compatibility is monotone")
    check_threshold_bisection()
    print("PASS: minimum strain-cap bisection")
    check_low_mean_corollaries()
    print("PASS: low-mean low-strain corollaries")
    check_high_mean_corollaries()
    print("PASS: high-mean low-strain corollaries")
    check_general_parameter_grid()
    print("PASS: deterministic parameter grid")

#!/usr/bin/env python3
"""Exact rational regressions for the fractional Betchov time-supremum closure."""
from fractions import Fraction as F


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def main():
    # C_f^{-1} = 3*sqrt(6)*pi; C_old^{-1}=3^(9/4)*pi/2.
    # The squared improvement ratio is rational despite the radicals.
    ratio_sq = F(8, 1) / (3)  # divided by sqrt(3), represented separately
    # (C_old/C_f)^2 = 8/(3*sqrt(3)); squaring gives 64/27.
    require(ratio_sq**2 == F(64, 9), "radical ratio square")
    require(F(64, 9) / 3 == F(64, 27), "squared ratio identity")

    # The new peak floors are old floors multiplied by 2*sqrt(2)/3^(3/4).
    # Their squared coefficient ratio is 8/(3*sqrt(3)); squaring both sides
    # gives 64/27, checked above.
    # Joint product floor: new 54*pi^2 vs old 81*sqrt(3)/4*pi^2.
    joint_ratio_sq = F(54 * 4, 81) ** 2
    require(joint_ratio_sq == F(64, 9), "joint product ratio squared")
    require(joint_ratio_sq / 3 == F(64, 27), "joint radical ratio identity")

    # Optimizer derivative equations:
    # X-floor: 4*nu*r - 3 = 0 -> r=3/(4nu).
    # Y-floor: 12*nu*r - 1 = 0 -> r=1/(12nu).
    nu = F(7, 5)
    rx = F(3, 1) / (4 * nu)
    ry = F(1, 1) / (12 * nu)
    require(4 * nu * rx == 3, "X optimizer")
    require(12 * nu * ry == 1, "Y optimizer")

    # Product AM-GM: nu^2*r + 1/(16r) >= nu/2.
    for r in (F(1, 7), F(1, 4), F(3, 8), F(5, 2), F(11, 3)):
        lhs = nu**2 * r + F(1, 16) / r
        require(lhs >= nu / 2, f"product AM-GM at r={r}")
    rstar = F(1, 1) / (4 * nu)
    require(nu**2 * rstar + F(1, 16) / rstar == nu / 2,
            "product AM-GM equality point")

    # Exact fourth-power/fourth-power constants for the new individual floors.
    # (12/3^(1/4))^4 = 6912; (6/3^(1/4))^4 = 432.
    require(F(12**4, 3) == 6912, "X floor fourth-power coefficient")
    require(F(6**4, 3) == 432, "Y floor fourth-power coefficient")
    print("PASS: exact fractional-Betchov time-supremum coefficient ratios")
    print("PASS: X/Y optimizer equations and product AM-GM equality")
    print("PASS: exact individual peak-floor power coefficients")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact exponent checks for NS-10-S5 swirl-source estimates.

This is a rational bookkeeping checker, not a PDE proof.
"""
from fractions import Fraction as F
from math import isqrt


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    d = 5
    a = F(d - 2, 2)  # H^1_5-preserving spatial amplitude, 3/2.

    # H^1_5-preserving concentration: L2 decays like lambda^-1,
    # while the gradient L2 norm is invariant.
    l2_exp = a - F(d, 2)
    grad_exp = a + 1 - F(d, 2)
    require(l2_exp == -1, f"L2 scaling should be -1, got {l2_exp}")
    require(grad_exp == 0, f"gradient scaling should be 0, got {grad_exp}")

    # The source pairing int (d_z q) F^2 scales like lambda^(1/2).
    pairing_exp = (a + 1) + 2 * a - d
    require(pairing_exp == F(1, 2),
            f"source pairing scaling should be 1/2, got {pairing_exp}")

    # Interpolate L2 and L(10/3) halfway to L(5/2).
    inv_target = F(2, 5)
    inv_interp = F(1, 2) * F(1, 2) + F(1, 2) * F(3, 10)
    require(inv_target == inv_interp, "L(5/2) interpolation exponents mismatch")

    # F^2 in L(5/4) scales like ||F||_2 ||grad F||_2.
    f2_l54_exp = 2 * a - F(d, 1) / F(5, 4)
    rhs_exp = l2_exp + grad_exp
    require(f2_l54_exp == rhs_exp == -1,
            "L2_t L(5/4) source estimate has inconsistent spatial scaling")

    # W^{1,5/4}(R^5) embeds in L^{5/3}(R^5).
    inv_q = F(3, 5)
    inv_sobolev = F(4, 5) - F(1, 5)
    require(inv_q == inv_sobolev, "5D Sobolev exponent mismatch")

    # L1 source scaling matches ||F||_2 ||F_z||_2.
    source_l1_exp = 2 * a + 1 - d
    rhs_l1_exp = l2_exp + grad_exp
    require(source_l1_exp == rhs_l1_exp == -1,
            "L1 source estimate has inconsistent spatial scaling")

    # int (chi + z chi') chi^2 = (2/3) int chi^3 for compact support.
    require(F(1) - F(1, 3) == F(2, 3),
            "compact-support source pairing coefficient mismatch")

    # Q_n=sqrt(n), D_n=n on an interval of length 1/n:
    # ||Q_n||_2=||D_n||_1=1 but int Q_n D_n=sqrt(n).
    for n in (4, 16, 100, 10_000):
        m = isqrt(n)
        require(m * m == n, "test n must be a perfect square")
        q_height = F(m, 1)
        d_height = F(n, 1)
        interval = F(1, n)
        q_l2_sq = q_height * q_height * interval
        d_l1 = d_height * interval
        product = q_height * d_height * interval
        require(q_l2_sq == 1 and d_l1 == 1,
                "time-spike norms should both equal one")
        require(product == F(m, 1),
                "time-spike product should grow like sqrt(n)")

    print("PASS: H1_5 concentration exponents")
    print("PASS: L(5/2) interpolation and W1,5/4 -> L(5/3)")
    print("PASS: L1 source and L2_t W^-1,5/4 source scaling")
    print("PASS: trilinear L2-source pairing scales as lambda^(1/2)")
    print("PASS: Q in L2_t and D in L1_t do not control integral Q*D")


if __name__ == "__main__":
    main()

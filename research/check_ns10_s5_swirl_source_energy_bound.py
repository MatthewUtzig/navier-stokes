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
    a = F(d - 2, 2)  # H^1_5-preserving spatial amplitude exponent, 3/2.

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

    # Parabolic energy-class pulse F_lambda=lambda^(5/2)F(lambda^2 t,lambda x).
    # Both energy norms and ||F_lambda^2||_{L2_t L5/4_x} are invariant.
    ae = F(5, 2)
    f_linf_l2_exp = ae - F(5, 2)
    f_grad_l2time_exp = ae + 1 - F(5, 2) - 1
    f2_l2time_l54_exp = 2 * ae - 4 - 1
    require(f_linf_l2_exp == 0, "parabolic F L-infinity L2 norm must be invariant")
    require(f_grad_l2time_exp == 0, "parabolic gradient L2_t L2 norm must be invariant")
    require(f2_l2time_l54_exp == 0, "parabolic F^2 L2_t L5/4 norm must be invariant")

    # Heat response q_lambda has amplitude lambda^4. Its pointwise L5/3
    # norm grows like lambda, while its L2_t L5/3 norm is invariant.
    q_amp = 2 * ae - 1
    q_l53_exp = q_amp - 3
    q_l2time_l53_exp = q_l53_exp - 1
    source_amp = 2 * ae + 1
    source_l1time_l1_exp = source_amp - 5 - 2
    require(q_amp == 4 and q_l53_exp == 1,
            "parabolic heat response pointwise L5/3 scaling mismatch")
    require(q_l2time_l53_exp == 0,
            "parabolic heat response L2_t L5/3 norm must be invariant")
    require(source_amp == 6 and source_l1time_l1_exp == -1,
            "parabolic source L1_t L1_x scaling mismatch")

    # phi=(-Delta_5)^-1 q has amplitude lambda^2; U has amplitude lambda^2.
    # U.grad(q) has amplitude lambda^7 versus lambda^6 for q_t and source.
    phi_amp = q_amp - 2
    drift_amp = phi_amp + q_amp + 1
    q_time_amp = q_amp + 2
    drift_source_ratio = drift_amp - source_amp
    require(phi_amp == 2 and drift_amp == 7 and q_time_amp == 6,
            "lifted drift/source amplitude scaling mismatch")
    require(drift_source_ratio == q_l53_exp == 1,
            "drift/source ratio must grow with the pointwise critical Q norm")

    print("PASS: H1_5 concentration exponents")
    print("PASS: L(5/2) interpolation and W1,5/4 -> L(5/3)")
    print("PASS: L1 source and L2_t W^-1,5/4 source scaling")
    print("PASS: trilinear L2-source pairing scales as lambda^(1/2)")
    print("PASS: Q in L2_t and D in L1_t do not control integral Q*D")
    print("PASS: parabolic energy-class source pulse keeps energy norms fixed")
    print("PASS: pointwise Q grows while L2_t Q stays fixed")
    print("PASS: self-generated drift/source ratio scales like pointwise Q")


if __name__ == "__main__":
    main()

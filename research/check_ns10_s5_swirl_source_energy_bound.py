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
    ae = F(5, 2)
    f_linf_l2_exp = ae - F(5, 2)
    f_grad_l2time_exp = ae + 1 - F(5, 2) - 1
    f2_l2time_l54_exp = 2 * ae - 4 - 1
    require(f_linf_l2_exp == 0, "parabolic F L-infinity L2 norm must be invariant")
    require(f_grad_l2time_exp == 0, "parabolic gradient L2_t L2 norm must be invariant")
    require(f2_l2time_l54_exp == 0, "parabolic F^2 L2_t L5/4 norm must be invariant")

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

    phi_amp = q_amp - 2
    drift_amp = phi_amp + q_amp + 1
    q_time_amp = q_amp + 2
    drift_source_ratio = drift_amp - source_amp
    require(phi_amp == 2 and drift_amp == 7 and q_time_amp == 6,
            "lifted drift/source amplitude scaling mismatch")
    require(drift_source_ratio == q_l53_exp == 1,
            "drift/source ratio must grow with pointwise critical Q norm")

    # Power-weight tradeoff: dmu_alpha=r^(alpha+3)drdz.
    alpha_energy = F(0)
    alpha_transport = F(-2)
    div_energy = alpha_energy + 2
    div_transport = alpha_transport + 2
    source_weight_energy = alpha_energy + 1
    source_weight_transport = alpha_transport + 1
    require(div_energy == 2 and source_weight_energy == 1,
            "5D energy weight must retain divU=2 ur/r and physical r weight")
    require(div_transport == 0 and source_weight_transport == -1,
            "physical measure removes compression but requires r^-1 source weight")

    # For -1<=alpha<=0, interpolate u_theta^2 between weights r^-1 and r.
    for alpha in (F(-1), F(-1, 2), F(0)):
        div_coefficient = alpha + 2
        interpolated_weight = 2 * alpha + 1
        time_exponent = (1 + alpha) / 2
        viscosity_exponent = (1 - alpha) / 2
        require(F(-1) <= interpolated_weight <= F(1),
                "intermediate source weight must lie between r^-1 and r")
        require(F(1) <= div_coefficient <= F(2),
                "energy-controlled weights retain at least unit compression")
        require(time_exponent + viscosity_exponent == 1,
                "weighted source time/viscosity exponents must sum to one")
    require((1 + F(-1)) / 2 == 0 and (1 - F(-1)) / 2 == 1,
            "alpha=-1 source bound should be O(E0/nu), independent of T")

    # Near-axis pure-swirl profile:
    # u_theta=eps^(-3/2) r psi(r/eps) chi(z/eps).
    amp = F(-3, 2)
    radial_measure = F(3)  # r dr dz over r,z scales eps^3.
    kinetic_exp = 2 * (amp + 1) + radial_measure
    radial_grad_exp = 2 * amp + radial_measure
    angular_grad_exp = 2 * amp + radial_measure
    axial_grad_exp = 2 * amp + radial_measure
    weighted_source_exp = (2 * amp - 1) + radial_measure
    require(kinetic_exp == 2, "near-axis swirl kinetic energy should be O(eps^2)")
    require(radial_grad_exp == angular_grad_exp == axial_grad_exp == 0,
            "near-axis swirl physical dissipation should remain O(1)")
    require(weighted_source_exp == -1,
            "physical-measure swirl source should grow like eps^-1")

    print("PASS: H1_5 concentration exponents")
    print("PASS: L(5/2) interpolation and W1,5/4 -> L(5/3)")
    print("PASS: L1 source and L2_t W^-1,5/4 source scaling")
    print("PASS: trilinear L2-source pairing scales as lambda^(1/2)")
    print("PASS: Q in L2_t and D in L1_t do not control integral Q*D")
    print("PASS: parabolic energy-class source pulse and endpoint obstruction")
    print("PASS: self-generated drift/source ratio scales like pointwise Q")
    print("PASS: weighted-measure transport/source tradeoff and alpha interval")
    print("PASS: near-axis profile defeats physical-measure source bound")


if __name__ == "__main__":
    main()

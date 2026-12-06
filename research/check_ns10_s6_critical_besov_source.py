#!/usr/bin/env python3
"""Exact-rational scaling checks for the NS-10-S6 Besov source criteria."""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    d = F(5)
    p, q = F(5, 4), F(5, 3)

    # Bernstein L^(5/4) -> L^(5/3) costs one spatial frequency.
    bernstein = d * (1 / p - 1 / q)
    require(bernstein == 1, "Bernstein exponent must equal one")

    # The source derivative contributes one more frequency.
    derivative = F(1)
    heat_integral = F(-2)
    require(bernstein + derivative + heat_integral == 0,
            "L-infinity time source criterion must be frequency-neutral")

    # Cauchy-Schwarz in time changes the heat kernel factor to 2^j.
    l2_time_kernel = F(1)
    require(bernstein + derivative - 1 - l2_time_kernel == 0,
            "L2-time B1 source criterion must be frequency-neutral")

    # Five-dimensional parabolic scaling F_lambda=lambda^(5/2)F(lambda^2 t,lambda x).
    f_amplitude = F(5)
    f_l54_spatial = f_amplitude - d / p
    require(f_l54_spatial == 1, "F^2 L5/4 scaling exponent must be one")

    # L-infinity_t B^0_(5/4,1): no time scaling, no Besov derivative.
    b0_linf_exponent = f_l54_spatial
    require(b0_linf_exponent == 1, "L-infinity B0 source scaling mismatch")

    # L2_t B^1_(5/4,1): one spatial derivative and one L2-time factor.
    b1_l2_exponent = f_l54_spatial + 1 - 1
    require(b1_l2_exponent == 1, "L2 B1 source scaling mismatch")

    # q_lambda=lambda^4 q(lambda^2 t,lambda x), so L5/3 scales as lambda.
    q_amplitude = F(4)
    q_l53_exponent = q_amplitude - d / q
    require(q_l53_exponent == 1, "target Q L5/3 scaling mismatch")
    require(b0_linf_exponent == b1_l2_exponent == q_l53_exponent,
            "source and target criteria must have matching critical scaling")

    # Energy-class F norms remain invariant under the same parabolic scaling.
    f_linf_l2 = F(5, 2) - d / 2
    grad_f_l2time = F(5, 2) + 1 - d / 2 - 1
    require(f_linf_l2 == 0 and grad_f_l2time == 0,
            "energy-class F norms must be invariant")

    print("PASS: L5/4-to-L5/3 Bernstein and heat frequency exponents")
    print("PASS: L-infinity B0 and L2 B1 source estimates are critical")
    print("PASS: source and pointwise Q target have matching scaling")
    print("PASS: energy-class pulse leaves stronger Besov norms uncontrolled")


if __name__ == "__main__":
    main()

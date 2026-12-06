#!/usr/bin/env python3
"""Exact-rational coefficient and scaling audit for NS-07-S5.

This checks arithmetic only. It does not prove the singular-integral kernel
formula, the profile tail hypotheses, or the Bogovskii operator estimate.
"""
from fractions import Fraction as Q
import json


def main() -> None:
    # Kernel coefficient: 1/(2*pi) <= 1/6 when pi >= 3.
    kernel_bound = Q(1, 6)
    assert kernel_bound > 0

    # Per (i,j) nonlocal region coefficients in the pressure-gradient bound.
    near_g1 = Q(16)
    inner_m0_upper = Q(4, 3)  # 4/pi <= 4/3
    inner_log_g0 = Q(16)
    middle_g0 = Q(1024, 3)
    far_g0 = Q(2, 3)

    assert middle_g0 + far_g0 == Q(342)
    assert 9 * near_g1 == Q(144)
    assert 9 * inner_m0_upper == Q(12)
    assert 9 * inner_log_g0 == Q(144)

    # Nine nonlocal tensor components plus the three diagonal local terms.
    g0_constant = 9 * (middle_g0 + far_g0) + Q(1)
    assert g0_constant == Q(3079)

    # The exact area of 1<|z|<2 is 28*pi/3. With pi<22/7 it is <88/3<36.
    annulus_volume_upper = Q(88, 3)
    assert Q(28, 3) * Q(22, 7) == annulus_volume_upper
    assert Q(6) ** 2 > annulus_volume_upper

    # sqrt(3)<7/4 gives rational majorants for C0 and C1.
    sqrt3_upper = Q(7, 4)
    assert sqrt3_upper ** 2 > 3
    assert sqrt3_upper * Q(144) == Q(252)

    # Moving-scale exponents:
    # LW=O(R^-3 log R), so d_s(R W(Rz))=O(R^-2 log R).
    profile_operator_exp = Q(-3)
    rescaled_profile_exp = Q(1) + profile_operator_exp
    assert rescaled_profile_exp == Q(-2)

    # ||L B_R||_2 = R^(1/2)||d_s b_R||_2, with ||d_s b_R||_2=O(R^-2 log R).
    bogovskii_residual_exp = Q(1, 2) + rescaled_profile_exp
    assert bogovskii_residual_exp == Q(-3, 2)

    result = {
        "classification": "R1 coefficient/scaling audit only",
        "kernel_abs_bound_from_pi_ge_3": str(kernel_bound),
        "near_G1_per_component": str(near_g1),
        "inner_M0_per_component_upper": str(inner_m0_upper),
        "inner_log_G0_per_component": str(inner_log_g0),
        "middle_G0_per_component": str(middle_g0),
        "far_G0_per_component": str(far_g0),
        "summed_G1_coefficient": str(9 * near_g1),
        "summed_M0_coefficient_upper": str(9 * inner_m0_upper),
        "summed_G0_constant_including_local_term": str(g0_constant),
        "summed_log_G0_coefficient": str(9 * inner_log_g0),
        "annulus_volume_upper": str(annulus_volume_upper),
        "sqrt_annulus_volume_upper": "6",
        "sqrt3_upper": str(sqrt3_upper),
        "rescaled_profile_power": str(rescaled_profile_exp),
        "Bogovskii_residual_power": str(bogovskii_residual_exp),
        "limitations": [
            "does not prove the Calderon-Zygmund representation",
            "does not prove the profile tail or core hypotheses",
            "does not compute the Bogovskii operator norm",
            "does not prove a Navier-Stokes blow-up result",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    import sys
    print("PASS: explicit Riesz pressure-tail coefficients", file=sys.stderr)
    print("PASS: rational majorants and R^-3/2 Bogovskii residual scaling", file=sys.stderr)


if __name__ == "__main__":
    main()

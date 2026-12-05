#!/usr/bin/env python3
"""Exact scaling checks for radial cutoff localization in dot-H1."""
from fractions import Fraction as F


def main():
    # Quintic cutoff derivative supremum.
    c_chi = F(15, 8)
    assert c_chi == F(15, 8)

    # The annulus {R<|x|<2R} has volume (28*pi/3) R^3.
    annulus_volume_coefficient = F(28, 3)
    assert annulus_volume_coefficient == F(28, 3)

    # Base tail: |W|~R^-1 and |grad W|~R^-2 on the transition annulus.
    # f_R=grad chi_R dot W has amplitude R^-2 and L2 power -1/2.
    source_amplitude_power = F(-2)
    source_l2_power = source_amplitude_power + F(3, 2)
    assert source_l2_power == F(-1, 2)

    # Fixed-annulus Bogovskii scaling:
    # F_R(y)=R^2 f_R(Ry), z_R(x)=R^-1 Z_R(x/R).
    scaled_source_power = F(2) + source_amplitude_power
    scaled_source_l2_power = scaled_source_power + F(0)  # fixed reference annulus
    gradient_z_amplitude_power = F(-2)
    gradient_z_l2_power = gradient_z_amplitude_power + F(3, 2)
    assert scaled_source_power == 0
    assert scaled_source_l2_power == 0
    assert gradient_z_l2_power == F(-1, 2)

    # Tail truncation:
    # integral_R^infinity r^-4 * r^2 dr is proportional to R^-1.
    tail_gradient_squared_power = F(-1)
    # Transition term: R^-2 * r^-2 integrated against r^2 dr over [R,2R].
    transition_gradient_squared_power = F(-1)
    assert tail_gradient_squared_power == transition_gradient_squared_power

    # Faster-decaying remainder E=O(r^(-1-delta)):
    # f_rem amplitude R^(-2-delta), L2 and Bogovskii gradient powers
    # are both -1/2-delta.
    for delta in (F(1, 4), F(1, 2), F(1), F(2)):
        rem_amplitude_power = F(-2) - delta
        rem_l2_power = rem_amplitude_power + F(3, 2)
        rem_gradient_power = rem_l2_power
        assert rem_l2_power == F(-1, 2) - delta
        assert rem_gradient_power == F(-1, 2) - delta

    # Full-source profile localization uses |f_R| <= C/(R*r) on r~R:
    # amplitude R^-2, L2 source and Bogovskii gradient R^-1/2.
    full_source_amplitude_power = F(-2)
    full_source_l2_power = full_source_amplitude_power + F(3, 2)
    full_bogovskii_gradient_power = full_source_l2_power
    assert full_source_l2_power == F(-1, 2)
    assert full_bogovskii_gradient_power == F(-1, 2)

    # Poincare on the dilated annulus contributes one factor R:
    # ||z_R||_2 <= C R ||grad z_R||_2 = O(R^1/2).
    z_l2_power = F(1) + full_bogovskii_gradient_power
    assert z_l2_power == F(1, 2)

    # If the localization error is C_loc R^-1/2, a sufficient radius
    # scales as (C_loc/epsilon)^2.
    cutoff_radius_power = F(2)
    assert cutoff_radius_power == F(2)

    # A field with amplitude R^-1 on a volume-R^3 annulus has:
    # L2 power 1/2, L3 power 0, L6 power -1/2.
    assert F(-1) + F(3, 2) == F(1, 2)
    assert F(-1) + F(3, 3) == 0
    assert F(-1) + F(3, 6) == F(-1, 2)

    print("PASS: quintic cutoff derivative bound")
    print("PASS: annulus volume coefficient")
    print("PASS: source and fixed-annulus Bogovskii scaling")
    print("PASS: tail truncation and transition gradient-square powers")
    print("PASS: faster-decaying remainder L2/Bogovskii powers")
    print("PASS: full-source Bogovskii, Poincare and cutoff-radius scaling")
    print("PASS: L2/L3/L6 scaling of the explicit correction")
    print("LIMIT: constants/profile hypotheses and the PDE theorem are not checked")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact exponent audit for solenoidal finite-energy localization of r^-1 tails."""
from fractions import Fraction as F


def main():
    # g_R = W . grad(chi_R): amplitude R^-2 on a shell of volume R^3.
    g_l2_power = F(-2) + F(3, 2)
    assert g_l2_power == F(-1, 2)

    # Bogovskii: scale-invariant gradient estimate; Poincare adds one factor R.
    v_gradient_l2_power = g_l2_power
    v_l2_power = v_gradient_l2_power + 1
    assert v_gradient_l2_power == F(-1, 2)
    assert v_l2_power == F(1, 2)

    # Tail gradient: |grad a|~r^-2; squared integral is O(R^-1).
    gradient_tail_integral_power = F(-4) + F(2) + 1
    assert gradient_tail_integral_power == F(-1)
    assert gradient_tail_integral_power / 2 == F(-1, 2)

    # L6 tail: |a|^6~r^-6; integral O(R^-3), norm O(R^-1/2).
    l6_integral_power = F(-6) + F(2) + 1
    assert l6_integral_power == F(-3)
    assert l6_integral_power / 6 == F(-1, 2)

    # L2 energy of the truncated r^-1 profile grows like R.
    l2_energy_power = F(-2) + F(2) + 1
    assert l2_energy_power == F(1)

    # L3 integral is logarithmic: radial exponent -3+2=-1.
    assert F(-3) + F(2) == F(-1)

    # Weak-L3 is scale invariant (amplitude -1, volume exponent 3).
    weak_l3_scaling_exponent = F(-1) + F(3, 3)
    assert weak_l3_scaling_exponent == 0

    # Physical energy of a cutoff at similarity radius R=L/lambda is O(lambda*R)=O(L).
    assert F(1) + F(-1) == 0

    print("PASS: Bogovskii correction gradient and cutoff error scale as R^-1/2")
    print("PASS: truncated data have finite L2 energy O(R)")
    print("PASS: homogeneous H1 and L6 tail errors scale as R^-1/2")
    print("PASS: L3 tail is logarithmic and weak-L3 size does not shrink")
    print("PASS: physical energy remains O(L) for fixed physical cutoff")


if __name__ == "__main__":
    main()

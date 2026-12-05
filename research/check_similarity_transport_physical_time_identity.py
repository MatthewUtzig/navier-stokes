#!/usr/bin/env python3
"""Exact exponent checks for SIMILARITY_TRANSPORT_PHYSICAL_TIME_IDENTITY.md.

This checks only change-of-variables exponents, not the PDE or profile bounds.
"""
from fractions import Fraction


def main() -> None:
    # W=e^(-s/2) V(e^(-s/2)y), dy=e^(3s/2) dx.
    tw_amplitude = Fraction(-3, 2)
    l2_norm_amplitude = tw_amplitude + Fraction(3, 4)
    assert l2_norm_amplitude == Fraction(-3, 4)
    physical_derivative_amplitude = -l2_norm_amplitude
    assert physical_derivative_amplitude == Fraction(3, 4)

    # Cube the L2 norm and convert ds to dt: dt=e^(-s)ds, ds=e^s dt.
    cubed_l2_weight = 3 * l2_norm_amplitude
    physical_time_weight = cubed_l2_weight + 1
    assert cubed_l2_weight == Fraction(-9, 4)
    assert physical_time_weight == Fraction(-5, 4)

    # e^(-s)=T-t, hence the weight is (T-t)^(5/4).
    l3_weight_exponent = Fraction(5, 4) / 3
    assert l3_weight_exponent == Fraction(5, 12)

    # Far-field coordinates: rho=log|x|+s/2, so rho-s/2=log|x|.
    assert Fraction(1, 2) - Fraction(1, 2) == 0

    print("PASS: similarity Jacobian, time-weight, and far-field exponent checks")
    print("NOTE: exact identities only; profile regularity and certificate bounds remain external")


if __name__ == "__main__":
    main()

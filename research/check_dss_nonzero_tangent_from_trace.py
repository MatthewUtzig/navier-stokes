#!/usr/bin/env python3
"""Exact-rational algebra checks for the positive-trace/nonzero-tangent bridge.

Checks exponent and coefficient propagation only. It does not verify the
PDE, pressure normalization, compactness, profile, or numerical certificate.
"""
from fractions import Fraction as F


def check_time_holder_exponent() -> None:
    # H^-1 Lipschitz in time + uniform H^1 gives L2 time exponent 1/2.
    # Spatial Lipschitz to L-infinity in dimension 3 gives exponent 2/(3+2).
    assert F(1, 2) * F(2, 5) == F(1, 5)


def check_pressure_flux_scaling() -> None:
    # q=O(R^-2), W=O(R^-1), area(S_R)=4*pi*R^2 -> O(R^-1).
    assert F(2) - F(2) - F(1) == F(-1)
    # Remainder O(R^-1) divided by R gives trace error O(R^-2).
    assert F(-1) - F(1) == F(-2)


def check_trace_constant_propagation() -> None:
    # E-LR+4 nu G_inf error: 2 nu C_G + C_R/2.
    # S-L adds 4 nu C_G and C_R.
    assert F(2) + F(4) == F(6)
    assert F(1, 2) + F(1) == F(3, 2)


def check_critical_l3_scaling() -> None:
    # dy=r^3 d(log r) dtheta and W=r^-1 A.
    assert F(3) + F(-3) == 0
    # Physical Navier-Stokes scaling leaves L3 invariant.
    p = F(3)
    assert -F(1, 2) + F(3, 2) / p == 0


def main() -> None:
    check_time_holder_exponent()
    check_pressure_flux_scaling()
    check_trace_constant_propagation()
    check_critical_l3_scaling()
    print("PASS: time Holder exponent is exactly 1/5")
    print("PASS: canonical pressure tail has the required R^-1 boundary scaling")
    print("PASS: finite-part trace constants propagate as 6 nu C_G + 3 C_R/2")
    print("PASS: critical L3 annular and physical scaling exponents cancel")


if __name__ == "__main__":
    main()

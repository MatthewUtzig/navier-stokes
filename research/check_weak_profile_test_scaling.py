#!/usr/bin/env python3
"""Exact exponent audit for the weak DSS profile-to-physical test transform.

This checks scaling bookkeeping only; it does not solve or numerically
approximate the Navier-Stokes equations.
"""
from fractions import Fraction as F


def check_dimension(dimension: int) -> None:
    d = F(dimension)
    measure_exponent = F(1) + d / 2  # dt dx = tau^(1+d/2) ds dy
    test_exponent = (d - 1) / 2

    # u has tau^(-1/2); d_t(Phi) adds tau^(-test_exponent-1).
    time_exponent = measure_exponent - F(1, 2) - test_exponent - 1

    # grad(u) has tau^(-1); grad(Phi) adds tau^(-test_exponent-1/2).
    diffusion_exponent = measure_exponent - 1 - test_exponent - F(1, 2)

    # u tensor u has tau^(-1); grad(Phi) has the same exponent as above.
    transport_exponent = measure_exponent - 1 - test_exponent - F(1, 2)

    assert time_exponent == 0, (dimension, time_exponent)
    assert diffusion_exponent == 0, (dimension, diffusion_exponent)
    assert transport_exponent == 0, (dimension, transport_exponent)

    # Integrating (1/2) y.grad(W) by parts contributes -d/2 W;
    # combined with +1/2 W this is -(d-1)/2 W.
    integrated_dilation_coefficient = F(1, 2) - d / 2
    assert integrated_dilation_coefficient == -test_exponent


def main() -> None:
    for d in range(2, 9):
        check_dimension(d)

    assert F(3 - 1, 2) == 1  # The 3D weak test has tau^(-1) scaling.
    three_dimensional_w_coefficient = F(1, 2) - F(3, 2)
    three_dimensional_y_drift_coefficient = -F(1, 2)
    assert three_dimensional_w_coefficient == -1
    assert three_dimensional_y_drift_coefficient == F(-1, 2)
    print("PASS: time, diffusion, and transport exponents cancel in dimensions 2..8")
    print("PASS: the integrated dilation coefficient is -(d-1)/2")
    print("PASS: in 3D the test weight is tau^(-1), with weak drift coefficients -1 and -1/2")


if __name__ == "__main__":
    main()

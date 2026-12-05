#!/usr/bin/env python3
"""Exact-rational exponent checks for the DSS -> BKM Sobolev/Besov hierarchy.

This checker verifies algebraic exponents and scale covariance only. It does
not certify a profile, BKM slab lower bound, Fourier constant, or NS solution.
"""
from fractions import Fraction as F


def sobolev_exponents(s: F) -> tuple[F, F, F, F]:
    s = F(s)
    if s <= F(5, 2):
        raise ValueError("the Sobolev interpolation family requires s > 5/2")
    theta = F(3, 2) / (s - 1)
    energy_power = (1 - theta) / (2 * theta)
    time_power = (1 + theta) / (2 * theta)
    inverse_theta = 1 / theta

    assert 0 < theta < 1
    assert inverse_theta == F(2, 3) * (s - 1)
    assert energy_power == (2 * s - 5) / 6
    assert time_power == (2 * s + 1) / 6
    # D_0 scales like lambda^-1 and |J| like lambda^-2.
    # The lower bound must scale like ||u||_{dot H^s}: lambda^(s-1/2).
    assert energy_power + 2 * time_power == s - F(1, 2)
    return theta, inverse_theta, energy_power, time_power


def besov_endpoint_floor(bkm_lower: F, constant_upper: F, duration: F) -> F:
    b = F(bkm_lower)
    c = F(constant_upper)
    length = F(duration)
    if b <= 0 or c <= 0 or length <= 0:
        raise ValueError("BKM lower bound, embedding constant and duration must be positive")
    return b / (c * length)


def check_grid() -> int:
    checked = 0
    for k in range(1, 1001):
        s = F(5, 2) + F(k, 100)
        theta, inv_theta, energy_power, time_power = sobolev_exponents(s)
        assert energy_power > 0
        assert time_power > 1
        assert inv_theta > 1
        checked += 1
    return checked


def check_special_cases() -> None:
    theta, inv_theta, energy, time = sobolev_exponents(F(8, 3))
    assert theta == F(9, 10)
    assert inv_theta == F(10, 9)
    assert energy == F(1, 18)
    assert time == F(19, 18)
    # Raising M >= C^(-10/9) b^(10/9) D^(-1/18) L^(-19/18)
    # to power 18 gives the previous M^18 estimate.
    assert 18 * inv_theta == 20
    assert 18 * energy == 1
    assert 18 * time == 19

    theta3, _, energy3, time3 = sobolev_exponents(F(3))
    assert theta3 == F(3, 4)
    assert energy3 == F(1, 6)
    assert time3 == F(7, 6)

    theta4, _, energy4, time4 = sobolev_exponents(F(4))
    assert theta4 == F(1, 2)
    assert energy4 == F(1, 2)
    assert time4 == F(3, 2)

    # Exact endpoint Besov slab estimate for illustrative rational inputs.
    assert besov_endpoint_floor(F(3, 5), F(2), F(3, 1000)) == F(100)


def check_endpoint_limit_algebra() -> None:
    # The Sobolev time exponent approaches 1 and the energy exponent 0
    # as s decreases to 5/2 from above.
    for k in (1, 2, 5, 10, 100):
        s = F(5, 2) + F(1, 10**k)
        _, _, energy, time = sobolev_exponents(s)
        assert energy == F(1, 10**k) / 3
        assert time == 1 + F(1, 10**k) / 3


def main() -> None:
    count = check_grid()
    check_special_cases()
    check_endpoint_limit_algebra()
    print(f"PASS: {count} exact-rational Sobolev exponents")
    print("PASS: s=8/3, s=3, s=4 special cases")
    print("PASS: endpoint Besov slab bound")
    print("PASS: s -> 5/2+ limit and Navier-Stokes scaling covariance")


if __name__ == "__main__":
    main()

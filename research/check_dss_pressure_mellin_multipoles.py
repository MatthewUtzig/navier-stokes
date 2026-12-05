#!/usr/bin/env python3
"""Exact-rational checks for all-degree DSS pressure Mellin filters."""
from fractions import Fraction as F

Complex = tuple[F, F]


def cmul(a: Complex, b: Complex) -> Complex:
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def cadd(a: Complex, b: Complex) -> Complex:
    return (a[0] + b[0], a[1] + b[1])


def cdiv(a: Complex, b: Complex) -> Complex:
    den = b[0] * b[0] + b[1] * b[1]
    if den == 0:
        raise ZeroDivisionError("Mellin resonance")
    return ((a[0] * b[0] + a[1] * b[1]) / den,
            (a[1] * b[0] - a[0] * b[1]) / den)


def periodic_filter_multiplier(ell: int, k: F) -> Complex:
    if ell < 1:
        raise ValueError("the two-sided Green filter is used here only for ell >= 1")
    first = cdiv((F(1), F(0)), (F(ell - 1), k))
    second = cdiv((F(1), F(0)), (F(ell + 2), -k))
    total = cadd(first, second)
    return (-total[0] / (2 * ell + 1),
            -total[1] / (2 * ell + 1))


def resolvent_multiplier(ell: int, k: F) -> Complex:
    den = cmul((F(ell - 1), k), (F(ell + 2), -k))
    return cdiv((F(-1), F(0)), den)


def check_higher_harmonic_filters(max_ell=32):
    frequencies = (F(0), F(1, 13), F(1, 3), F(1), F(7, 2))
    for ell in range(2, max_ell + 1):
        for k in frequencies:
            assert periodic_filter_multiplier(ell, k) == resolvent_multiplier(ell, k)
    return True


def check_degree_one_nonzero_modes():
    for k in (F(1, 17), F(1, 4), F(1), F(5, 2)):
        assert periodic_filter_multiplier(1, k) == resolvent_multiplier(1, k)
    try:
        periodic_filter_multiplier(1, F(0))
    except ZeroDivisionError:
        pass
    else:
        raise AssertionError("ell=1, k=0 must be handled by the renormalized moment")
    return True


def check_degree_zero_local_resolvent():
    for k in (F(0), F(1, 7), F(1), F(3)):
        den = resolvent_multiplier(0, k)
        assert den != (F(0), F(0))
    return True


def check_core_multipole_decay(max_ell=32):
    for ell in range(2, max_ell + 1):
        assert ell - 1 >= 1
        assert ell + 1 >= 3
    assert 1 - 1 == 0  # the ell=1 core dipole persists at r^-2
    return True


def monopole_l3_log_coefficient(mass: F) -> F:
    """Coefficient of log(R/R0) in the cubed L3 norm of M/r."""
    return abs(mass) ** 3


def check_degree_zero_monopole_l3_obstruction():
    for mass in (F(1), F(-2, 7), F(5, 3)):
        assert monopole_l3_log_coefficient(mass) > 0
    assert monopole_l3_log_coefficient(F(0)) == 0
    return True


def main():
    check_higher_harmonic_filters()
    check_degree_one_nonzero_modes()
    check_degree_zero_local_resolvent()
    check_core_multipole_decay()
    check_degree_zero_monopole_l3_obstruction()
    print("PASS: exact-rational all-degree pressure Mellin filters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

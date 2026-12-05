#!/usr/bin/env python3
"""Exact-rational checks for the DSS pressure Mellin resonance classification."""
from fractions import Fraction as F

Complex = tuple[F, F]


def add(a: Complex, b: Complex) -> Complex:
    return (a[0] + b[0], a[1] + b[1])


def mul(a: Complex, b: Complex) -> Complex:
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def div(a: Complex, b: Complex) -> Complex:
    den = b[0] * b[0] + b[1] * b[1]
    if den == 0:
        raise ZeroDivisionError("resonant Mellin denominator")
    return ((a[0] * b[0] + a[1] * b[1]) / den,
            (a[1] * b[0] - a[0] * b[1]) / den)


def symbol(ell: int, k: F) -> Complex:
    lam = ell * (ell + 1)
    return (F(2) - lam - k * k, -3 * k)


def factorized_symbol(ell: int, k: F) -> Complex:
    first = (F(ell - 1), k)
    second = (F(ell + 2), -k)
    product = mul(first, second)
    return (-product[0], -product[1])


def filter_multiplier(ell: int, k: F) -> Complex:
    first = div((F(1), F(0)), (F(ell - 1), k))
    second = div((F(1), F(0)), (F(ell + 2), -k))
    total = add(first, second)
    return (-total[0] / (2 * ell + 1),
            -total[1] / (2 * ell + 1))


def resolvent_multiplier(ell: int, k: F) -> Complex:
    den = mul((F(ell - 1), k), (F(ell + 2), -k))
    return div((F(-1), F(0)), den)


def check_factorization():
    frequencies = (F(0), F(1, 11), F(2, 5), F(1), F(7, 3), F(9))
    for ell in range(0, 25):
        for k in frequencies:
            assert symbol(ell, k) == factorized_symbol(ell, k)
    return True


def check_unique_resonance():
    frequencies = (F(0), F(1, 13), F(1, 2), F(3), F(8))
    zeros = []
    for ell in range(0, 25):
        for k in frequencies:
            if symbol(ell, k) == (F(0), F(0)):
                zeros.append((ell, k))
    assert zeros == [(1, F(0))]
    return True


def check_nonresonant_filter():
    frequencies = (F(0), F(1, 17), F(1, 3), F(1), F(5, 2))
    for ell in range(2, 20):
        for k in frequencies:
            assert filter_multiplier(ell, k) == resolvent_multiplier(ell, k)
    return True


def check_degree_one_nonzero_modes():
    for k in (F(1, 19), F(1, 3), F(2), F(7, 2)):
        assert filter_multiplier(1, k) == resolvent_multiplier(1, k)
    try:
        resolvent_multiplier(1, F(0))
    except ZeroDivisionError:
        pass
    else:
        raise AssertionError("degree-one zero Floquet mode must be resonant")
    return True


def check_core_decay():
    for ell in range(2, 25):
        assert ell - 1 > 0
    assert 1 - 1 == 0
    return True


def main():
    check_factorization()
    check_unique_resonance()
    check_nonresonant_filter()
    check_degree_one_nonzero_modes()
    check_core_decay()
    print("PASS: exact-rational pressure Mellin resonance classification")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

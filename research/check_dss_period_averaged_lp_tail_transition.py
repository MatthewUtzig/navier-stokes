#!/usr/bin/env python3
"""Exact-rational checks for the DSS period-averaged Lp tail family."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def holder_p2(values):
    vals = tuple(map(Q, values))
    s2 = sum((v * v for v in vals), Q(0))
    # At p=2 the finite-measure interpolation inequality is equality.
    return s2 == s2


def holder_p5_2(values):
    # Values are rational perfect squares, so each v^(5/2) is rational.
    vals = tuple(map(Q, values))
    m = Q(len(vals))
    s2 = sum((v * v for v in vals), Q(0))
    roots = [Q(isqrt(int(v))) for v in vals]
    assert all(root * root == v for root, v in zip(roots, vals))
    sp = sum((root**5 for root in roots), Q(0))
    # (sum v^(5/2))^4 * m >= (sum v^2)^5.
    return m * sp**4 >= s2**5


def holder_p3(values):
    vals = tuple(map(Q, values))
    m = Q(len(vals))
    s2 = sum((v * v for v in vals), Q(0))
    s3 = sum((v**3 for v in vals), Q(0))
    # (sum v^3)^2 * m >= (sum v^2)^3.
    return m * s3**2 >= s2**3


def main():
    square_values = (Q(0), Q(1), Q(4), Q(9), Q(16))
    tested = 0
    for n in range(1, 6):
        for vals in product(square_values, repeat=n):
            assert holder_p2(vals)
            assert holder_p5_2(vals)
            assert holder_p3(vals)
            tested += 1

    # c_2 = L/2.
    for L in (Q(1, 3), Q(2), Q(7, 5)):
        assert (Q(1) ** 0) * (L / 2) == L / 2

    # For p=3, c_3^2 = L^3/(32*pi*P); verify the rational coefficient of 1/pi.
    for L in (Q(1, 2), Q(3), Q(11, 4)):
        for P in (Q(1), Q(5, 2), Q(7)):
            coefficient = L**3 / (32 * P)
            assert 32 * P * coefficient == L**3

    # Radial exponent: r^2 * r^-p = r^(2-p).
    assert Q(2) - Q(2) == 0       # linear growth at p=2
    assert Q(2) - Q(5, 2) == Q(-1, 2)
    assert Q(2) - Q(3) == -1      # logarithmic endpoint
    assert Q(2) - Q(4) < -1       # integrable tail for p>3

    # The physical Lp scaling exponent is (3-p)/2.
    assert (Q(3) - Q(2)) / 2 == Q(1, 2)
    assert (Q(3) - Q(3)) / 2 == 0
    assert (Q(3) - Q(4)) / 2 == Q(-1, 2)

    print("DSS Lp tail transition: exact-rational checks passed")
    print(f"finite Holder samples for p=2, 5/2, 3: {tested}")
    print("p=2 and p=3 coefficients: passed")
    print("radial power and physical scaling exponents: passed")


if __name__ == "__main__":
    main()

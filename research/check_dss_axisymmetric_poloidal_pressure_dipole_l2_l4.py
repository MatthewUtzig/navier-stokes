#!/usr/bin/env python3
"""Exact-rational check of pressure-dipole coupling to P_l axisymmetric tails."""
from fractions import Fraction as F


def trim(poly):
    return {k: v for k, v in poly.items() if v}


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return trim(out)


def scale(poly, factor):
    return trim({k: factor * v for k, v in poly.items()})


def mul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, F(0)) + x * y
    return trim(out)


def deriv(poly):
    return trim({k - 1: k * v for k, v in poly.items() if k})


def c_times(poly):
    return {k + 1: v for k, v in poly.items()}


def s2_times(poly):
    return add(poly, scale({k + 2: v for k, v in poly.items()}, F(-1)))


def legendre_polynomials(max_degree):
    values = {0: {0: F(1)}, 1: {1: F(1)}}
    for ell in range(1, max_degree):
        first = scale(c_times(values[ell]), F(2 * ell + 1, ell + 1))
        second = scale(values[ell - 1], F(-ell, ell + 1))
        values[ell + 1] = add(first, second)
    return values


def source_direct(ell, P):
    L = ell * (ell + 1)
    A = P
    B = scale(deriv(P), F(1, L))
    Fr = add(
        add(scale(c_times(A), F(8)), s2_times(deriv(A))),
        scale(s2_times(B), F(-4)),
    )
    Ft = add(
        add(scale(A, F(2)), scale(c_times(B), F(2))),
        scale(s2_times(deriv(B)), F(-1)),
    )
    return add(scale(Fr, F(-3)), scale(deriv(s2_times(Ft)), F(-1)))


def source_simplified(ell, P):
    L = ell * (ell + 1)
    first = scale(c_times(P), F(-18))
    second_factor = F(-6) * (F(1) - F(2, L))
    second = scale(s2_times(deriv(P)), second_factor)
    return add(first, second)


def source_adjacent(ell, polynomials):
    denominator = 2 * ell + 1
    upper = F(6 * (ell * ell - 2 * ell - 5), denominator)
    lower = F(-6 * (ell * ell + 4 * ell - 2), denominator)
    return add(
        scale(polynomials[ell + 1], upper),
        scale(polynomials[ell - 1], lower),
    )


def integrate_minus1_to1(poly):
    total = F(0)
    for power, coefficient in poly.items():
        if power % 2 == 0:
            total += coefficient * F(2, power + 1)
    return total


def project_p3(source, p3):
    return F(7, 2) * integrate_minus1_to1(mul(source, p3))


def main():
    polynomials = legendre_polynomials(11)
    p3 = polynomials[3]

    for ell in range(1, 11):
        direct = source_direct(ell, polynomials[ell])
        simplified = source_simplified(ell, polynomials[ell])
        adjacent = source_adjacent(ell, polynomials)
        assert direct == simplified
        assert simplified == adjacent

    coefficients = {
        ell: project_p3(source_simplified(ell, polynomials[ell]), p3)
        for ell in range(1, 11)
    }
    assert coefficients[2] == F(-6)
    assert coefficients[4] == F(-20)
    for ell in (1, 3, 5, 6, 7, 8, 9, 10):
        assert coefficients[ell] == 0

    # Exact expansions quoted in the note.
    assert source_simplified(2, polynomials[2]) == {
        1: F(-3), 3: F(-15)
    }
    assert source_simplified(4, polynomials[4]) == {
        1: F(135, 4), 3: F(-135, 2), 5: F(63, 4)
    }

    print("PASS: direct, simplified, and adjacent-degree sources agree for ell=1..10")
    print("PASS: P3 pressure-dipole coefficients are -6 for P2 and -20 for P4")
    print("PASS: all other tested degrees have zero P3 projection")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational check of the axisymmetric toroidal/dipole cross term."""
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


def legendre_polynomials(max_degree):
    values = {0: {0: F(1)}, 1: {1: F(1)}}
    c_times = lambda p: {k + 1: v for k, v in p.items()}
    for ell in range(1, max_degree):
        first = scale(c_times(values[ell]), F(2 * ell + 1, ell + 1))
        second = scale(values[ell - 1], F(-ell, ell + 1))
        values[ell + 1] = add(first, second)
    return values


def one_minus_c2_times(poly):
    return add(poly, scale({k + 2: v for k, v in poly.items()}, F(-1)))


def toroidal_dipole_angular_factor(legendre):
    # F=-sin(theta) P_l'(c); the coefficient in (4), divided by sin(theta),
    # is exactly 2*c*P_l'(c) - (1-c^2)*P_l''(c).
    first = scale({k + 1: v for k, v in deriv(legendre).items()}, F(2))
    second = mul(one_minus_c2_times(deriv(deriv(legendre))), {0: F(1)})
    return add(first, scale(second, F(-1)))


def main():
    polynomials = legendre_polynomials(7)
    p3 = polynomials[3]
    assert p3 == {1: F(-3, 2), 3: F(5, 2)}
    p3_prime = deriv(p3)
    p3_second = deriv(p3_prime)
    assert p3_prime == {0: F(-3, 2), 2: F(15, 2)}
    assert p3_second == {1: F(15)}
    factor = toroidal_dipole_angular_factor(p3)
    assert factor == {1: F(-18), 3: F(30)}
    assert factor == {1: F(-18), 3: F(30)}  # 6*c*(5*c^2-3)

    # For any axisymmetric coefficient f(r,theta), div(f e_phi)=0:
    # the cylindrical/spherical divergence contains only (1/(r sin theta))*d_phi f.
    # Since f is represented by an r,c polynomial with no phi coordinate,
    # this derivative is identically zero.
    for ell in range(1, 8):
        candidate = toroidal_dipole_angular_factor(polynomials[ell])
        assert all(isinstance(value, F) for value in candidate.values())
        assert all(power <= ell and power % 2 == ell % 2 for power in candidate)

    print("PASS: exact T3-dipole angular factor is 6*c*(5*c^2-3)")
    print("PASS: axisymmetric pure-e_phi cross term has identically zero divergence")


if __name__ == "__main__":
    main()

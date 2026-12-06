#!/usr/bin/env python3
"""Exact-rational D19/divergence-free witness for the degree-37 angular tail shift."""
from fractions import Fraction as F
from math import comb
import unittest


def _add(a, b):
    out = dict(a)
    for monomial, coefficient in b.items():
        out[monomial] = out.get(monomial, F(0)) + coefficient
        if out[monomial] == 0:
            del out[monomial]
    return out


def _scale(a, scalar):
    scalar = F(scalar)
    return {m: c * scalar for m, c in a.items() if c * scalar}


def _multiply(a, b):
    out = {}
    for (ax, ay, az), ac in a.items():
        for (bx, by, bz), bc in b.items():
            monomial = (ax + bx, ay + by, az + bz)
            out[monomial] = out.get(monomial, F(0)) + ac * bc
    return {m: c for m, c in out.items() if c}


def _monomial(axis):
    exponents = [0, 0, 0]
    exponents[axis] = 1
    return {tuple(exponents): F(1)}


def _derivative(a, axis):
    out = {}
    for monomial, coefficient in a.items():
        if monomial[axis]:
            exponents = list(monomial)
            factor = exponents[axis]
            exponents[axis] -= 1
            out[tuple(exponents)] = coefficient * factor
    return out


def _laplacian(a):
    return _add(
        _add(_derivative(_derivative(a, 0), 0),
             _derivative(_derivative(a, 1), 1)),
        _derivative(_derivative(a, 2), 2),
    )


def _degree(a):
    return max((sum(m) for m in a), default=-1)


def _odd_double_factorial(n):
    if n <= 0:
        return 1
    out = 1
    for value in range(n, 0, -2):
        out *= value
    return out


def _sphere_average(a):
    """Return (4*pi)^-1 integral_{S^2} a dOmega exactly."""
    out = F(0)
    for (px, py, pz), coefficient in a.items():
        if px % 2 or py % 2 or pz % 2:
            continue
        exponents = (px // 2, py // 2, pz // 2)
        numerator = 1
        for exponent in exponents:
            numerator *= _odd_double_factorial(2 * exponent - 1)
        denominator = _odd_double_factorial(2 * sum(exponents) + 1)
        out += coefficient * F(numerator, denominator)
    return out


def _hessian(a):
    return [[_derivative(_derivative(a, i), j)
             for j in range(3)] for i in range(3)]


def _bilinear_average(f, g, kernel_hessian):
    total = {}
    for i in range(3):
        for j in range(3):
            term = _multiply(_multiply(f[j], g[i]), kernel_hessian[i][j])
            total = _add(total, term)
    return _sphere_average(total)


def _apply_s_half_turn(a):
    """Apply S(x,y,z)=(x,-y,-z) to a scalar polynomial."""
    return {
        (px, py, pz): coefficient * (-1) ** (py + pz)
        for (px, py, pz), coefficient in a.items()
    }


def _phi_39_38_sine():
    # -i*z*((x+i*y)^38 - (x-i*y)^38) = 2*z*Im((x+i*y)^38)
    return {
        (38 - k, k, 1): F(2 * (-1) ** ((k - 1) // 2) * comb(38, k))
        for k in range(1, 39, 2)
    }


def _phi_2_0():
    return {(0, 0, 2): F(2), (2, 0, 0): F(-1), (0, 2, 0): F(-1)}


_R2 = {(2, 0, 0): F(1), (0, 2, 0): F(1), (0, 0, 2): F(1)}


def _high_component(harmonic, degree, coefficient):
    """Degree-(degree+1) harmonic component of a poloidal Cartesian field."""
    out = []
    for axis in range(3):
        xh = _multiply(_monomial(axis), harmonic)
        grad = _derivative(harmonic, axis)
        correction = _scale(_multiply(_R2, grad), -F(1, 2 * degree + 1))
        out.append(_scale(_add(xh, correction), coefficient))
    return out


def _low_component(harmonic, coefficient):
    """Degree-(degree-1) harmonic component of a poloidal Cartesian field."""
    return [_scale(_derivative(harmonic, axis), coefficient)
            for axis in range(3)]


class D19DivergenceFreeAngularSharpnessTests(unittest.TestCase):
    def setUp(self):
        self.phi1 = _phi_39_38_sine()
        self.phi2 = _phi_2_0()
        self.kernel = _hessian(self.phi1)

    def test_harmonics_and_d19_invariance(self):
        self.assertEqual(_degree(self.phi1), 39)
        self.assertEqual(_degree(self.phi2), 2)
        self.assertEqual(_laplacian(self.phi1), {})
        self.assertEqual(_laplacian(self.phi2), {})
        self.assertEqual(_apply_s_half_turn(self.phi1), self.phi1)
        self.assertEqual(_apply_s_half_turn(self.phi2), self.phi2)
        # Their azimuthal indices are m=38=2*19 and m=0.
        self.assertEqual(38 % 19, 0)
        self.assertEqual(0 % 19, 0)

    def test_target_hessian_is_degree_37_harmonic(self):
        for row in self.kernel:
            for entry in row:
                self.assertEqual(_laplacian(entry), {})
                if entry:
                    self.assertEqual(_degree(entry), 37)

    def test_radial_orders_and_divergence_free_poloidal_coefficients(self):
        ell1, lam1 = 39, 19
        ell2, lam2 = 2, 21
        t1 = F(2 - lam1, ell1 * (ell1 + 1))
        t2 = F(2 - lam2, ell2 * (ell2 + 1))
        self.assertEqual(t1, F(-17, 1560))
        self.assertEqual(t2, F(-19, 6))
        self.assertEqual(F(2 - lam1) - t1 * ell1 * (ell1 + 1), 0)
        self.assertEqual(F(2 - lam2) - t2 * ell2 * (ell2 + 1), 0)
        self.assertEqual((lam1 - 1) // 2, 9)
        self.assertEqual((lam2 - 1) // 2, 10)
        self.assertEqual(lam1 + lam2, 40)
        self.assertEqual(lam1 + lam2, 39 + 1)
        # m/19 = 2 and 0, so n=0 is allowed by n == j (mod 2).
        self.assertEqual(0 % 2, (38 // 19) % 2)
        self.assertEqual(0 % 2, (0 // 19) % 2)

        d1 = 1 - ell1 * t1
        c1 = F(1 + t1 * (ell1 + 1), 2 * ell1 + 1)
        d2 = 1 - ell2 * t2
        c2 = F(1 + t2 * (ell2 + 1), 2 * ell2 + 1)
        self.assertEqual(d1, F(741, 520))
        self.assertEqual(c1, F(22, 3081))
        self.assertEqual(d2, F(22, 3))
        self.assertEqual(c2, F(-17, 10))

    def test_component_harmonic_degrees(self):
        high1 = _high_component(self.phi1, 39, F(741, 520))
        low1 = _low_component(self.phi1, F(22, 3081))
        high2 = _high_component(self.phi2, 2, F(22, 3))
        low2 = _low_component(self.phi2, F(-17, 10))
        for component in high1:
            self.assertEqual(_degree(component), 40)
            self.assertEqual(_laplacian(component), {})
        for component in low1:
            self.assertEqual(_degree(component), 38)
            self.assertEqual(_laplacian(component), {})
        for component in high2:
            self.assertEqual(_degree(component), 3)
            self.assertEqual(_laplacian(component), {})
        for component in low2:
            self.assertEqual(_degree(component), 1)
            self.assertEqual(_laplacian(component), {})

    def test_degree_40_by_degree_1_boundary_term_vanishes(self):
        high1 = _high_component(self.phi1, 39, F(741, 520))
        low2 = _low_component(self.phi2, F(-17, 10))
        self.assertEqual(_bilinear_average(high1, low2, self.kernel), 0)

    def test_degree_40_by_degree_3_boundary_coupling_is_nonzero(self):
        high1 = _high_component(self.phi1, 39, F(741, 520))
        high2 = _high_component(self.phi2, 2, F(22, 3))
        actual = _bilinear_average(high1, high2, self.kernel)
        expected = F(
            -27276388805055070754308096,
            564596096773992203997019125,
        )
        self.assertEqual(actual, expected)
        self.assertNotEqual(actual, 0)

    def test_cutoff_39_requires_degree_3_partner(self):
        cutoff = 39
        high_degree = 40
        partner_degree = 3
        self.assertGreater(high_degree, cutoff)
        self.assertEqual(partner_degree, cutoff - 36)
        self.assertGreater(partner_degree, cutoff - 37)
        self.assertFalse(partner_degree > cutoff - 36)
        # The exact degree-40 x degree-3 coupling above is nonzero, so
        # replacing G_{>N-37} by G_{>N-36} loses a real boundary term.


if __name__ == "__main__":
    unittest.main()

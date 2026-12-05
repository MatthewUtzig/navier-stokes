#!/usr/bin/env python3
"""Exact-rational tests for the next-order no-l=5 selection rule."""
from fractions import Fraction as F
import random
import unittest

from check_dss_next_order_no_l5_resonance import (
    check_sample, cross_a_d, degree, random_poly, self_c,
)


class NextOrderNoL5Tests(unittest.TestCase):
    def test_generic_a_d_cross_degree_bound(self):
        p = {0: F(1, 3), 1: F(-2), 2: F(5, 7), 3: F(4, 5)}
        q = {0: F(2), 1: F(-1, 3), 2: F(7, 4)}
        r = {0: F(-3, 5), 1: F(1, 2), 2: F(2, 7)}
        _, _, source = cross_a_d(F(2), F(3, 5), p, q, r)
        self.assertLessEqual(degree(source), 4)
        self.assertEqual(source.get(5, F(0)), 0)

    def test_generic_c_self_degree_bound(self):
        f = {0: F(1, 2), 1: F(-3, 4), 2: F(2, 5)}
        g = {0: F(-1, 3), 1: F(5, 6)}
        j = {0: F(2, 7), 1: F(-4, 9)}
        _, _, source = self_c(f, g, j)
        self.assertLessEqual(degree(source), 4)
        self.assertEqual(source.get(5, F(0)), 0)

    def test_random_exact_polynomial_samples(self):
        rng = random.Random(20261205)
        for _ in range(256):
            check_sample(
                F(rng.randint(-3, 3), rng.randint(1, 5)),
                F(rng.randint(-3, 3), rng.randint(1, 5)),
                random_poly(rng, 3),
                random_poly(rng, 2),
                random_poly(rng, 2),
                random_poly(rng, 2),
                random_poly(rng, 1),
                random_poly(rng, 1),
            )

    def test_free_l3_harmonic_pressure_mode_is_included(self):
        # One-half gradient of gamma*r^-4*P3 has P=-2*gamma*P3,
        # Q=-gamma*P3'/2, and R=0: degrees 3,2,0 respectively.
        gamma = F(3, 7)
        p3 = {1: F(-3, 2), 3: F(5, 2)}
        p = {k: -2 * gamma * v for k, v in p3.items()}
        p3_prime = {0: F(-3, 2), 2: F(15, 2)}
        q = {k: -gamma * v / 2 for k, v in p3_prime.items()}
        r = {}
        check_sample(
            F(1), F(2, 3), p, q, r,
            {0: F(1), 1: F(2), 2: F(-1)},
            {0: F(1), 1: F(-1, 2)},
            {0: F(2), 1: F(1, 3)},
        )

    def test_log_l3_velocity_mode_is_included(self):
        # E=(L/2)*(-4*P3*e_r+grad_S(P3)) has the same degree class.
        L = F(5, 11)
        p3 = {1: F(-3, 2), 3: F(5, 2)}
        p = {k: -2 * L * v for k, v in p3.items()}
        p3_prime = {0: F(-3, 2), 2: F(15, 2)}
        q = {k: -L * v / 2 for k, v in p3_prime.items()}
        check_sample(
            F(3, 2), F(-4, 5), p, q, {},
            {0: F(2), 1: F(-1), 2: F(3, 4)},
            {0: F(1, 5), 1: F(2, 3)},
            {0: F(-1), 1: F(3, 7)},
        )

    def test_l5_is_the_resonant_mode_for_r_minus_six(self):
        self.assertEqual(30 - 5 * 6, 0)

    def test_modes_zero_through_four_are_nonresonant(self):
        for ell in range(5):
            self.assertNotEqual(30 - ell * (ell + 1), 0)

    def test_swirl_zero_case(self):
        check_sample(
            F(1), F(0),
            {0: F(1), 3: F(2)}, {1: F(1)}, {2: F(3)},
            {0: F(1), 2: F(1)}, {0: F(1)}, {1: F(1)},
        )

    def test_nonzero_swirl_case(self):
        check_sample(
            F(2), F(7, 5),
            {0: F(-1), 1: F(2), 3: F(1)},
            {0: F(3), 2: F(-2)},
            {1: F(1, 3), 2: F(2, 3)},
            {0: F(2), 1: F(-1), 2: F(4)},
            {0: F(1), 1: F(3)},
            {0: F(-2), 1: F(1, 4)},
        )

    def test_high_radial_d_degree_rejected(self):
        with self.assertRaises(ValueError):
            check_sample(F(1), F(1), {4: F(1)}, {}, {}, {}, {}, {})

    def test_high_polar_d_degree_rejected(self):
        with self.assertRaises(ValueError):
            check_sample(F(1), F(1), {}, {3: F(1)}, {}, {}, {}, {})

    def test_high_azimuthal_d_degree_rejected(self):
        with self.assertRaises(ValueError):
            check_sample(F(1), F(1), {}, {}, {3: F(1)}, {}, {}, {})

    def test_high_radial_c_degree_rejected(self):
        with self.assertRaises(ValueError):
            check_sample(F(1), F(1), {}, {}, {}, {3: F(1)}, {}, {})

    def test_high_polar_c_degree_rejected(self):
        with self.assertRaises(ValueError):
            check_sample(F(1), F(1), {}, {}, {}, {}, {2: F(1)}, {})

    def test_high_azimuthal_c_degree_rejected(self):
        with self.assertRaises(ValueError):
            check_sample(F(1), F(1), {}, {}, {}, {}, {}, {2: F(1)})

    def test_float_amplitude_rejected(self):
        with self.assertRaises(TypeError):
            check_sample(1.0, F(1), {}, {}, {}, {}, {}, {})

    def test_boolean_coefficient_rejected(self):
        with self.assertRaises(TypeError):
            check_sample(F(1), F(1), {0: True}, {}, {}, {}, {}, {})


    def test_exhaustive_monomial_basis_for_cross_interaction(self):
        # The cross source is bilinear in (alpha,sigma) and (P,Q,R).
        # Checking every basis pair is an exact coefficient-level audit,
        # stronger than random coefficient sampling.
        amplitudes = [F(1), F(0)]
        for amp in amplitudes:
            for component, max_degree in ((0, 3), (1, 2), (2, 2)):
                for power in range(max_degree + 1):
                    coeffs = [{}, {}, {}]
                    coeffs[component] = {power: F(1)}
                    _, _, source = cross_a_d(
                        amp, F(0), *coeffs
                    )
                    self.assertLessEqual(degree(source), 4)
                    self.assertEqual(source.get(5, F(0)), 0)
                    _, _, source = cross_a_d(
                        F(0), amp, *coeffs
                    )
                    self.assertLessEqual(degree(source), 4)
                    self.assertEqual(source.get(5, F(0)), 0)

    def test_exhaustive_quadratic_basis_for_c_self_interaction(self):
        # For a quadratic polynomial map, diagonal basis evaluations plus
        # polarized pair evaluations determine every coefficient exactly.
        basis = []
        for component, max_degree in ((0, 2), (1, 1), (2, 1)):
            for power in range(max_degree + 1):
                vector = [{}, {}, {}]
                vector[component] = {power: F(1)}
                basis.append(vector)
        for i, left in enumerate(basis):
            _, _, diagonal = self_c(*left)
            self.assertLessEqual(degree(diagonal), 4)
            self.assertEqual(diagonal.get(5, F(0)), 0)
            for right in basis[i + 1:]:
                combined = [
                    {k: left[c].get(k, F(0)) + right[c].get(k, F(0))
                     for k in set(left[c]) | set(right[c])}
                    for c in range(3)
                ]
                _, _, polarized = self_c(*combined)
                self.assertLessEqual(degree(polarized), 4)
                self.assertEqual(polarized.get(5, F(0)), 0)


if __name__ == "__main__":
    unittest.main()

import unittest
from fractions import Fraction as F

from check_ns06_residual_degree_correction import (
    as_fraction,
    boundary_margin,
    homotopy_margin,
    rational_sqrt,
    residual_radius,
)


class ResidualDegreeCorrectionTests(unittest.TestCase):
    def test_additive_residual_exact_radius(self):
        a, b, k, eps = F(1), F(1), F(1, 4), F(3, 64)
        self.assertEqual(residual_radius(a, b, k, eps), F(3, 8))
        self.assertEqual(boundary_margin(a, b, k, eps, F(3, 8)), 0)

    def test_radius_threshold_separates_under_and_over_radius(self):
        args = (F(1), F(1), F(1, 4), F(3, 64))
        self.assertLess(boundary_margin(*args, F(5, 16)), 0)
        self.assertEqual(boundary_margin(*args, F(3, 8)), 0)
        self.assertEqual(boundary_margin(*args, F(7, 16)), F(9, 256))

    def test_homotopy_stays_strictly_outside_zero(self):
        r, m = F(7, 16), F(9, 256)
        for theta in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
            self.assertGreater(homotopy_margin(r, m, theta), 0)

    def test_zero_residual_recovers_previous_constant(self):
        a, b, k = F(2), F(3), F(1, 4)
        self.assertEqual(residual_radius(a, b, k, F(0)), F(3, 8))
        self.assertEqual(residual_radius(a, b, k, F(0)), b * k / a)

    def test_quadratic_residual_constant(self):
        a, b, c, k = F(1), F(1), F(2), F(1, 4)
        eps = c * k**2
        self.assertEqual(residual_radius(a, b, k, eps), F(1, 2))
        self.assertEqual(boundary_margin(a, b, k, eps, F(9, 16)), F(13, 256))

    def test_general_residual_envelope(self):
        a, b, k, eps = F(1), F(1), F(3, 5), F(4, 25)
        r = residual_radius(a, b, k, eps)
        self.assertEqual(r, F(4, 5))
        lower = max(b * k / a, rational_sqrt(eps / a))
        upper = b * k / a + rational_sqrt(eps / a)
        self.assertLessEqual(lower, r)
        self.assertLessEqual(r, upper)

    def test_non_square_discriminant_is_not_rounded(self):
        self.assertIsNone(rational_sqrt(F(5, 16)))
        self.assertIsNone(residual_radius(F(1), F(1), F(1, 4), F(1, 16)))

    def test_rational_parameter_sweep(self):
        for a in (F(1, 2), F(1), F(2)):
            for b in (F(0), F(1, 3), F(1), F(2)):
                for k in (F(0), F(1, 5), F(1, 2)):
                    bk = b * k
                    for disc_root in (bk, bk + F(1, 7), bk + F(2, 3)):
                        eps = (disc_root**2 - bk**2) / (4 * a)
                        radius = residual_radius(a, b, k, eps)
                        expected = (bk + disc_root) / (2 * a)
                        self.assertEqual(radius, expected)
                        self.assertEqual(boundary_margin(a, b, k, eps, radius), 0)
                        over = radius + F(1, 17)
                        margin = boundary_margin(a, b, k, eps, over)
                        self.assertGreater(margin, 0)
                        if radius > 0:
                            self.assertLess(boundary_margin(a, b, k, eps, radius / 2), 0)
                        for theta in (F(0), F(1, 2), F(1)):
                            self.assertGreater(homotopy_margin(over, margin, theta), 0)

    def test_float_inputs_rejected(self):
        with self.assertRaises(TypeError):
            as_fraction(0.5)
        with self.assertRaises(TypeError):
            residual_radius(1.0, 1, 1, 0)

    def test_invalid_parameters_fail_closed(self):
        with self.assertRaises(ValueError):
            residual_radius(F(0), F(1), F(1), F(0))
        with self.assertRaises(ValueError):
            residual_radius(F(1), F(-1), F(1), F(0))


if __name__ == "__main__":
    unittest.main()

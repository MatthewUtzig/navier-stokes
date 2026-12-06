"""Exact algebra checks for the five-dimensional swirl lift.

These tests do not prove the PDE integrations by parts or Hardy inequality.
"""
from fractions import Fraction as F
import itertools
import unittest


def div3_linear(ur_over_r, z_slope):
    # ur = a*r, uz = b*z; div_3 = ur_r + ur/r + uz_z.
    return ur_over_r + ur_over_r + z_slope


def div5_linear(ur_over_r, z_slope):
    # Lift V=(ur*x'/r, uz) in R^4 x R.
    return ur_over_r + 3 * ur_over_r + z_slope


class TestFiveDimensionalSwirlLift(unittest.TestCase):
    def test_divergence_lift_from_three_dimensional_incompressibility(self):
        for a in (F(-3), F(-1, 2), F(0), F(1, 3), F(4)):
            b = -2 * a
            self.assertEqual(div3_linear(a, b), 0)
            self.assertEqual(div5_linear(a, b), 2 * a)

    def test_gamma_xi_source_and_forcing_transform(self):
        for xi, r in itertools.product((F(-2), F(-1, 3), F(0), F(1, 2), F(3)), (F(1, 10), F(1), F(5))):
            gamma = r * r * xi
            self.assertEqual(gamma ** 2 / r ** 4, xi ** 2)
            self.assertEqual(gamma ** 4 / r ** 7, r * xi ** 4)

    def test_radial_compression_has_positive_l2_production(self):
        for a, xi in itertools.product((F(-2), F(-1, 4), F(0), F(1, 3), F(3)), (F(-2), F(0), F(1, 2))):
            production = -a * xi * xi
            if a < 0:
                self.assertGreaterEqual(production, 0)
            elif a > 0:
                self.assertLessEqual(production, 0)
            else:
                self.assertEqual(production, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

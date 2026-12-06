"""Exact-rational algebra checks for symmetric three-ring kinematics.

The tests validate only the stated finite-dimensional mutual-interaction
identities for arbitrary positive kernel weights. They are not a PDE solver.
"""
from fractions import Fraction
import unittest


def three_ring_rates(gamma, d, k1, k2, z2):
    if gamma <= 0 or d <= 0 or min(k1, k2, z2) <= 0:
        raise ValueError("gamma, spacing, and kernel weights must be positive")
    radial = (-2 * gamma * d * k2,
              -2 * gamma * d * k1,
              -2 * gamma * d * k2)
    axial = (gamma * z2, Fraction(0), -gamma * z2)
    gap_rates = (axial[1] - axial[0], axial[2] - axial[1])
    return radial, axial, gap_rates


class SymmetricThreeRingTests(unittest.TestCase):
    def test_inward_radial_and_equal_gap_contraction(self):
        values = [Fraction(1, 17), Fraction(2, 3), Fraction(1),
                  Fraction(5, 2), Fraction(19)]
        for gamma in values:
            for d in values:
                for k1, k2, z2 in [
                    (Fraction(1, 3), Fraction(7, 5), Fraction(2, 9)),
                    (Fraction(11, 4), Fraction(1, 8), Fraction(13, 6)),
                    (Fraction(2), Fraction(2), Fraction(3)),
                ]:
                    radial, axial, gaps = three_ring_rates(gamma,d,k1,k2,z2)
                    self.assertTrue(all(v < 0 for v in radial))
                    self.assertEqual(axial, (gamma*z2, Fraction(0), -gamma*z2))
                    self.assertEqual(gaps, (-gamma*z2, -gamma*z2))

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            three_ring_rates(Fraction(0), Fraction(1), Fraction(1), Fraction(1), Fraction(1))


if __name__ == "__main__":
    unittest.main()

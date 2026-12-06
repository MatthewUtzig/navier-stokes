"""Exact-rational checks for the three-ring instantaneous sign balance.

These tests validate the algebra for positive rational kernel weights. They do
not validate a filament PDE model or establish a time-evolving collapse.
"""
from fractions import Fraction
import unittest


def inward_velocities(k1: Fraction, k2: Fraction):
    if k1 <= 0 or k2 <= 0:
        raise ValueError("kernel weights must be positive")
    gamma_minus = Fraction(1)
    gamma_plus = Fraction(2)
    gamma_mid = -3 * k2 / k1
    v_minus = -gamma_mid * k1 - 2 * gamma_plus * k2
    v_mid = (gamma_minus - gamma_plus) * k1
    v_plus = 2 * gamma_minus * k2 + gamma_mid * k1
    return gamma_mid, (v_minus, v_mid, v_plus)


class ThreeRingBalanceTests(unittest.TestCase):
    def test_exact_identity_for_varied_positive_rational_kernels(self):
        ratios = [
            Fraction(1, 100), Fraction(1, 7), Fraction(1, 2),
            Fraction(1), Fraction(3, 2), Fraction(7), Fraction(100),
        ]
        scales = [Fraction(1, 13), Fraction(2), Fraction(19, 3)]
        for ratio in ratios:
            for scale in scales:
                k1 = scale
                k2 = ratio * scale
                gamma_mid, velocities = inward_velocities(k1, k2)
                self.assertEqual(gamma_mid, -3 * ratio)
                self.assertEqual(velocities, (-k2, -k1, -k2))
                self.assertTrue(all(v < 0 for v in velocities))

    def test_rejects_nonpositive_kernel_weights(self):
        for k1, k2 in [(Fraction(0), Fraction(1)),
                       (Fraction(1), Fraction(0)),
                       (Fraction(-1), Fraction(1))]:
            with self.assertRaises(ValueError):
                inward_velocities(k1, k2)


if __name__ == "__main__":
    unittest.main()

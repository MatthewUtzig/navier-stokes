"""Exact-rational checks for the NS-10-S9 axisymmetric commutator obstruction.

The companion Markdown note proves the smooth-bump and PDE identities analytically.
This checker validates only the rational lower-bound arithmetic and k-scaling.
It is not a PDE solver and does not certify a blow-up result.
"""
from fractions import Fraction
import unittest


def sine_square_integral_lower_bound(k: int) -> Fraction:
    """Integral_{-1}^1 sin(k z)^2 dz >= 1 - 1/(2k), for integer k >= 1."""
    if k < 1:
        raise ValueError("k must be a positive integer")
    return Fraction(1, 1) - Fraction(1, 2 * k)


def radial_J_lower_bound() -> Fraction:
    """J >= (5/2) * 3^(-32), from the explicit C-infinity bump."""
    return Fraction(5, 2 * (3 ** 32))


def commutator_L2_squared_lower_bound() -> Fraction:
    """||K_k||_2^2 > 36 J > 90 * 3^(-32), using pi > 3."""
    return Fraction(90, 3 ** 32)


def lifted_divergence_upper_bound(k: int) -> Fraction:
    """||div_5 V_k||_infinity <= 4/k for the chosen cutoff normalization."""
    if k < 1:
        raise ValueError("k must be a positive integer")
    return Fraction(4, k)


def commutator_to_divergence_ratio_squared_lower_bound(k: int) -> Fraction:
    """Lower bound for ||K_k||_2^2 / ||div_5 V_k||_infinity^2."""
    d = lifted_divergence_upper_bound(k)
    return commutator_L2_squared_lower_bound() / (d * d)


class AxisymmetricLiftedCommutatorTests(unittest.TestCase):
    def test_sine_square_integral_has_uniform_positive_lower_bound(self):
        for k in range(1, 257):
            self.assertGreaterEqual(
                sine_square_integral_lower_bound(k), Fraction(1, 2)
            )

    def test_explicit_bump_radial_lower_bound_arithmetic(self):
        h4_hprime2_lower = Fraction(16, 3 ** 32)
        r_lower = Fraction(5, 4)
        interval_length = Fraction(1, 8)
        derived = r_lower * interval_length * h4_hprime2_lower
        self.assertEqual(derived, radial_J_lower_bound())
        self.assertGreater(radial_J_lower_bound(), Fraction(0, 1))

    def test_five_dimensional_measure_and_pi_lower_bound_constant(self):
        derived = 36 * radial_J_lower_bound()
        self.assertEqual(derived, commutator_L2_squared_lower_bound())
        self.assertEqual(commutator_L2_squared_lower_bound(), Fraction(90, 3 ** 32))

    def test_divergence_upper_bound_decays_like_inverse_frequency(self):
        for k in (1, 2, 3, 4, 8, 16, 32, 64, 128, 256):
            self.assertEqual(lifted_divergence_upper_bound(k) * k, Fraction(4, 1))

    def test_commutator_divergence_ratio_grows_quadratically(self):
        previous = Fraction(0, 1)
        for k in range(1, 129):
            ratio = commutator_to_divergence_ratio_squared_lower_bound(k)
            expected = Fraction(45 * k * k, 8 * (3 ** 32))
            self.assertEqual(ratio, expected)
            self.assertGreater(ratio, previous)
            previous = ratio

    def test_uniform_energy_class_scaling_is_consistent(self):
        # Suppressing fixed H, Z and derivative constants, the formulas give:
        # u^r,a = O(k^-1), u^z = O(k^-2),
        # partial_z u^r, partial_z a = O(1),
        # partial_z u^z = O(k^-1).
        for k in (1, 2, 4, 8, 16, 32, 64, 128):
            inv = Fraction(1, k)
            ur_envelope = inv + inv * inv
            uz_envelope = inv * inv
            a_envelope = inv + inv * inv
            dz_ur_envelope = 1 + 2 * inv + inv * inv
            dz_a_envelope = 1 + 2 * inv + inv * inv
            dz_uz_envelope = inv + inv * inv
            self.assertLessEqual(ur_envelope, 2 * inv)
            self.assertLessEqual(uz_envelope, inv * inv)
            self.assertLessEqual(a_envelope, 2 * inv)
            self.assertLessEqual(2 * a_envelope, 4 * inv)
            self.assertLessEqual(dz_ur_envelope, Fraction(4, 1))
            self.assertLessEqual(dz_a_envelope, Fraction(4, 1))
            self.assertLessEqual(dz_uz_envelope, 2 * inv)


if __name__ == "__main__":
    unittest.main(verbosity=2)

"""Exact-rational checks for the DSS perturbation energy/scaling note.

These checks audit coefficients and scaling exponents only. They do not
prove coercivity for a particular profile or validate a continuum spectrum.
"""
from fractions import Fraction
from math import exp
import unittest


def similarity_l2_coefficient(dimension: int) -> Fraction:
    """Net L2 coefficient from dilation drift and amplitude damping."""
    return Fraction(dimension, 4) - Fraction(1, 2)


def physical_gradient_l2_tau_exponent(dimension: int) -> Fraction:
    """Exponent alpha in ||grad_x u||_2 = tau**alpha ||grad_y W||_2."""
    return Fraction(dimension, 4) - 1


def serrin_slab_tau_exponent(dimension: int, q, r) -> Fraction:
    """Similarity exponent for the physical L^q_t L^r_x norm."""
    q = Fraction(q)
    r = Fraction(r)
    return Fraction(1, 1) / q - Fraction(1, 2) + Fraction(dimension, 2) / r


def period_contraction_factor(gamma, period) -> float:
    """L2 norm contraction implied by a uniform energy-form gap gamma."""
    return exp(-float(gamma) * float(period))


class DSSScalingTests(unittest.TestCase):
    def test_dimension_dependent_l2_coefficients(self):
        self.assertEqual(similarity_l2_coefficient(2), Fraction(0))
        self.assertEqual(similarity_l2_coefficient(3), Fraction(1, 4))
        self.assertEqual(similarity_l2_coefficient(4), Fraction(1, 2))
        self.assertEqual(similarity_l2_coefficient(5), Fraction(3, 4))

    def test_three_dimensional_gradient_rate(self):
        self.assertEqual(physical_gradient_l2_tau_exponent(3), Fraction(-1, 4))

    def test_critical_serrin_scaling(self):
        self.assertEqual(serrin_slab_tau_exponent(3, Fraction(4), Fraction(6)), 0)
        self.assertEqual(
            serrin_slab_tau_exponent(3, Fraction(16, 5), Fraction(8)), 0
        )

    def test_positive_coercivity_gap_contracts_per_period(self):
        factor = period_contraction_factor(Fraction(1, 4), Fraction(4))
        self.assertGreater(factor, 0.0)
        self.assertLess(factor, 1.0)


if __name__ == "__main__":
    unittest.main()

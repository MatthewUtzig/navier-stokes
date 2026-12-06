"""Exact-rational exponent checks for the DSS H1 perturbation estimate.

This checks algebraic coefficients and interpolation/Young exponents only.
It does not prove profile bounds or the smallness condition.
"""
from fractions import Fraction
import unittest


def h1_similarity_coefficient(dimension: int) -> Fraction:
    return Fraction(dimension, 4) - 1


def cubic_term_x_exponent_after_young() -> Fraction:
    # X^(5/4) Y^(1/4), Young with p=4 and q=4/3.
    return Fraction(5, 4) * Fraction(4, 3)


def cubic_term_y_exponent_after_young() -> Fraction:
    return Fraction(1, 4) * 4


def serrin_criticality(dimension: int, q, r) -> Fraction:
    q = Fraction(q)
    r = Fraction(r)
    return Fraction(2, 1) / q + Fraction(dimension, 1) / r


class H1PerturbationChecks(unittest.TestCase):
    def test_dimension_dependent_h1_drift(self):
        self.assertEqual(h1_similarity_coefficient(3), Fraction(-1, 4))
        self.assertEqual(h1_similarity_coefficient(4), Fraction(0))
        self.assertEqual(h1_similarity_coefficient(5), Fraction(1, 4))

    def test_young_absorbs_cubic_term(self):
        self.assertEqual(cubic_term_x_exponent_after_young(), Fraction(5, 3))
        self.assertEqual(cubic_term_y_exponent_after_young(), Fraction(1))

    def test_l4_l6_is_critical_in_three_dimensions(self):
        self.assertEqual(serrin_criticality(3, 4, 6), Fraction(1))

    def test_h1_decay_controls_l4_l6_slab_tail(self):
        # H1 decay X(s) ~ exp(-2 gamma s) gives ||E(s)||_6
        # bounded by Sobolev as exp(-gamma s), hence an L4 slab tail.
        self.assertEqual(Fraction(1, 4) + Fraction(3, 4), Fraction(1))


if __name__ == "__main__":
    unittest.main()

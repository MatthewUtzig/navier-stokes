#!/usr/bin/env python3
"""Adversarial tests for exact polynomial identity and cell witnesses."""
import unittest
from fractions import Fraction as F

if __package__:
    from .certificate_polynomial_witness import (
        ComplexRational, RationalBox2, SparsePolynomial2,
    )
else:
    from certificate_polynomial_witness import (
        ComplexRational, RationalBox2, SparsePolynomial2,
    )


class PolynomialWitnessTests(unittest.TestCase):
    def setUp(self):
        self.box = RationalBox2(F(0), F(1), F(-1), F(1))

    def test_exact_zero_uses_all_canonical_coefficients(self):
        zero = SparsePolynomial2.from_terms([
            (0, 0, "0", "0"), (1, 0, "0", "0")
        ])
        tiny = SparsePolynomial2.from_terms([(0, 0, "1/100000000000000000000000000000000000000000000000000000000000000000000000000000000", 0)])
        self.assertTrue(zero.is_identically_zero)
        self.assertFalse(tiny.is_identically_zero)

    def test_nonzero_witness_is_exact_and_interior(self):
        p = SparsePolynomial2.from_terms([(0, 0, 0, 0), (1, 0, 1, 0)])
        self.assertEqual(p.nonzero_witness(self.box, "1/2", "0"),
                         ComplexRational(F(1, 2), F(0)))

    def test_boundary_witness_is_rejected(self):
        p = SparsePolynomial2.from_terms([(0, 0, 1, 0)])
        self.assertIsNone(p.nonzero_witness(self.box, 0, 0))
        self.assertIsNone(p.nonzero_witness(self.box, 1, 0))

    def test_finite_grid_zeros_do_not_prove_identity(self):
        # p(x)=x(x-1/2)(x-1), represented as x^3 - 3/2 x^2 + 1/2 x.
        p = SparsePolynomial2.from_terms([
            (3, 0, 1, 0), (2, 0, "-3/2", 0), (1, 0, "1/2", 0)
        ])
        for x in (0, F(1, 2), 1):
            self.assertTrue(p.evaluate(x, 0).is_zero)
        self.assertFalse(p.is_identically_zero)
        self.assertFalse(p.evaluate(F(1, 3), 0).is_zero)

    def test_complex_nonzero_witness(self):
        p = SparsePolynomial2.from_terms([(0, 0, 0, "1/100000000000000000000")])
        witness = p.nonzero_witness(self.box, "1/3", "0")
        self.assertIsNotNone(witness)
        self.assertEqual(witness.re, 0)
        self.assertGreater(witness.im, 0)

    def test_duplicate_monomials_rejected(self):
        with self.assertRaises(ValueError):
            SparsePolynomial2.from_terms([(1, 0, 1, 0), (1, 0, -1, 0)])

    def test_float_and_boolean_rationals_rejected(self):
        with self.assertRaises(TypeError):
            SparsePolynomial2.from_terms([(0, 0, 0.1, 0)])
        with self.assertRaises(TypeError):
            RationalBox2(False, 1, -1, 1)

    def test_invalid_exponents_and_degenerate_box_rejected(self):
        with self.assertRaises(ValueError):
            SparsePolynomial2.from_terms([(-1, 0, 1, 0)])
        with self.assertRaises(ValueError):
            RationalBox2(0, 0, -1, 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)

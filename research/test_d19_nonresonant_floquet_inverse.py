import unittest
from fractions import Fraction

from check_d19_nonresonant_floquet_inverse import (
    nonresonant_inverse, radial_operator,
)


class NonresonantFloquetInverseTests(unittest.TestCase):
    def test_exact_polynomial_sources(self):
        for ell in range(6):
            for beta in (Fraction(2, 7), Fraction(-3, 5),
                         Fraction(5, 4), Fraction(7, 3)):
                for q in range(9):
                    source = [Fraction(j + 2, q + 1) for j in range(q + 1)]
                    g = nonresonant_inverse(source, ell, beta)
                    self.assertEqual(radial_operator(g, ell, beta), source)

    def test_rejects_resonance(self):
        with self.assertRaises(ValueError):
            nonresonant_inverse([Fraction(1)], 2, Fraction(-3))


if __name__ == "__main__":
    unittest.main()

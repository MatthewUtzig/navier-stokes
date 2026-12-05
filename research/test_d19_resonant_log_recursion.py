import unittest
from fractions import Fraction

from check_d19_resonant_log_recursion import (
    apply_resonant_operator, resonant_log_inverse,
)


class ResonantLogRecursionTests(unittest.TestCase):
    def test_mixed_polynomial_sources(self):
        for ell in range(13):
            for q in range(13):
                source = [Fraction(j * j - 2 * j + 3, q + 1)
                          for j in range(q + 1)]
                g = resonant_log_inverse(ell, source)
                got = apply_resonant_operator(ell, g)
                n = max(len(got), len(source))
                self.assertEqual(got + [Fraction(0)] * (n - len(got)),
                                 source + [Fraction(0)] * (n - len(source)))

    def test_zero_source_returns_zero_particular(self):
        self.assertEqual(resonant_log_inverse(3, []), [Fraction(0)])

    def test_constant_source_sign(self):
        ell = 4
        g = resonant_log_inverse(ell, [1])
        self.assertEqual(g, [Fraction(0), Fraction(-1, 2 * ell + 1)])


if __name__ == "__main__":
    unittest.main()

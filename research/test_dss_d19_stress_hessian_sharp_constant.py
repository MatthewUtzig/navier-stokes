import unittest
from fractions import Fraction

from check_dss_d19_stress_hessian_sharp_constant import (
    T_STAR,
    derivative_direct,
    derivative_factored,
    frobenius_factor,
    maximum_factor,
    maximum_hessian_norm_squared,
    previous_bound_squared,
    verify,
)


class D19StressHessianSharpConstantTests(unittest.TestCase):
    def test_derivative_factorization_is_exact(self):
        for k in range(101):
            t = Fraction(k, 100)
            self.assertEqual(derivative_direct(t), derivative_factored(t))

    def test_unique_interior_maximizer(self):
        self.assertEqual(T_STAR, Fraction(1, 38))
        self.assertEqual(frobenius_factor(T_STAR), maximum_factor())
        for t in (Fraction(0), Fraction(1, 100), Fraction(1, 20),
                  Fraction(1, 2), Fraction(99, 100), Fraction(1)):
            self.assertLessEqual(frobenius_factor(t), maximum_factor())

    def test_exact_maximum_and_integer_cap(self):
        self.assertEqual(
            maximum_hessian_norm_squared(),
            Fraction(4 * 37**37, 38**34),
        )
        self.assertLess(maximum_hessian_norm_squared(), 287**2)

    def test_improvement_over_previous_envelope(self):
        self.assertGreater(
            previous_bound_squared(),
            Fraction(9604, 100) * maximum_hessian_norm_squared(),
        )

    def test_domain_is_checked(self):
        for bad in (-1, Fraction(1001, 1000)):
            with self.assertRaisesRegex(ValueError, r"\[0, 1\]"):
                frobenius_factor(bad)
        with self.assertRaisesRegex(ValueError, "exact integer or Fraction"):
            frobenius_factor(0.5)

    def test_full_exact_rational_audit(self):
        result = verify()
        self.assertEqual(result["critical_point"], "1/38")
        self.assertEqual(result["sharp_constant_upper_integer"], 287)


if __name__ == "__main__":
    unittest.main()

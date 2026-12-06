import unittest
from fractions import Fraction

from research.certificate_to_physical_gradient_coefficient import (
    physical_gradient_exponent,
    synthetic_receipt,
    verify_receipt,
)


class CertificateToPhysicalGradientCoefficientTests(unittest.TestCase):
    def test_synthetic_receipt_gives_positive_exact_gap(self):
        result = verify_receipt(synthetic_receipt())
        self.assertEqual(result["eta_lower"], "2/275")
        self.assertEqual(result["physical_gradient_exponent"], "-1/4")
        self.assertEqual(result["classification"], "rational-receipt-arithmetic-only")

    def test_rejects_invalid_square_root_lower_bound(self):
        receipt = synthetic_receipt()
        receipt["sqrt_weight_lower"] = "9/10"
        with self.assertRaisesRegex(ValueError, r"q\^2 < weight_lower"):
            verify_receipt(receipt)

    def test_rejects_square_root_bound_too_weak(self):
        receipt = synthetic_receipt()
        receipt["sqrt_weight_lower"] = "1/2"
        with self.assertRaisesRegex(ValueError, "does not certify a positive eta"):
            verify_receipt(receipt)

    def test_rejects_nonpositive_margin(self):
        receipt = synthetic_receipt()
        receipt["profile_gradient_lower"] = "1/50"
        with self.assertRaises(ValueError):
            verify_receipt(receipt)

    def test_rejects_floats(self):
        receipt = synthetic_receipt()
        receipt["epsilon_upper"] = 0.01
        with self.assertRaisesRegex(ValueError, "floats are forbidden"):
            verify_receipt(receipt)

    def test_rejects_boolean_as_rational(self):
        receipt = synthetic_receipt()
        receipt["epsilon_upper"] = True
        with self.assertRaisesRegex(ValueError, "boolean"):
            verify_receipt(receipt)

    def test_rejects_negative_epsilon(self):
        receipt = synthetic_receipt()
        receipt["epsilon_upper"] = "-1/100"
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            verify_receipt(receipt)

    def test_rejects_missing_uniform_profile_lower_bound(self):
        receipt = synthetic_receipt()
        del receipt["profile_gradient_lower"]
        with self.assertRaisesRegex(ValueError, "missing receipt fields"):
            verify_receipt(receipt)

    def test_scaling_exponent_is_exactly_minus_one_quarter(self):
        self.assertEqual(physical_gradient_exponent(), Fraction(-1, 4))


if __name__ == "__main__":
    unittest.main(verbosity=2)

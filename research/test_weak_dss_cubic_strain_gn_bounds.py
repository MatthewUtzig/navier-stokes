import unittest
from decimal import Decimal, localcontext

from research.check_weak_dss_cubic_strain_gn_bounds import (
    PI_LOWER, _upper_cubic_bound, evaluate_certificate,
)

class WeakDSSCubicBoundTests(unittest.TestCase):
    def test_missing_certificate_is_incomplete_not_pass(self):
        result = evaluate_certificate({"certificate_available": False})
        self.assertEqual("INCOMPLETE", result["status"])
        self.assertFalse(result["rejected"])

    def test_small_lower_bounds_are_only_inconclusive(self):
        result = evaluate_certificate({
            "certificate_available": True, "C_upper": "1",
            "A_lower": "0.000001", "B_lower": "0.000001",
        })
        self.assertEqual("NOT_REJECTED_INCONCLUSIVE", result["status"])
        self.assertFalse(result["rejected"])
        self.assertGreater(Decimal(result["checks"]["A"]["upper"]), Decimal("0.000001"))
        self.assertGreater(Decimal(result["checks"]["B"]["upper"]), Decimal("0.000001"))

    def test_large_A_and_B_lower_bounds_reject(self):
        result = evaluate_certificate({
            "certificate_available": True, "C_upper": "1",
            "A_lower": "0.01", "B_lower": "0.01",
        })
        self.assertEqual("REJECTED", result["status"])
        self.assertTrue(result["checks"]["A"]["rejected"])
        self.assertTrue(result["checks"]["B"]["rejected"])

    def test_single_bound_violation_rejects(self):
        result = evaluate_certificate({
            "certificate_available": True, "C_upper": "1",
            "A_lower": "0", "B_lower": "0.001",
        })
        self.assertTrue(result["rejected"])
        self.assertFalse(result["checks"]["A"]["rejected"])
        self.assertTrue(result["checks"]["B"]["rejected"])

    def test_exact_upper_endpoint_is_not_rejected(self):
        a_upper = _upper_cubic_bound(Decimal("1"), 108)
        b_upper = _upper_cubic_bound(Decimal("1"), 256)
        result = evaluate_certificate({
            "certificate_available": True, "C_upper": "1",
            "A_lower": str(a_upper), "B_lower": str(b_upper),
        })
        self.assertEqual("NOT_REJECTED_INCONCLUSIVE", result["status"])

    def test_C_scaling_is_cubic(self):
        one = _upper_cubic_bound(Decimal("1"), 256)
        two = _upper_cubic_bound(Decimal("2"), 256)
        with localcontext() as ctx:
            ctx.prec = 90
            self.assertLess(abs(two / one - Decimal(8)), Decimal('1e-85'))

    def test_pi_lower_is_below_known_decimal_prefix(self):
        self.assertEqual(str(PI_LOWER), "3.14159265358979323846264338327950288419716939937510")

    def test_nonfinite_or_negative_values_rejected(self):
        for c in ("NaN", "Infinity", "-1", "0"):
            with self.subTest(c=c):
                with self.assertRaises(ValueError):
                    evaluate_certificate({
                        "certificate_available": True, "C_upper": c,
                        "A_lower": "0", "B_lower": "0",
                    })

    def test_extreme_decimal_range_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_certificate({
                "certificate_available": True, "C_upper": "1e9999999",
                "A_lower": "0", "B_lower": "0",
            })

    def test_boolean_not_accepted_as_decimal(self):
        with self.assertRaises(ValueError):
            evaluate_certificate({
                "certificate_available": True, "C_upper": True,
                "A_lower": "0", "B_lower": "0",
            })

    def test_outward_upper_bound_is_conservative(self):
        result = _upper_cubic_bound(Decimal("1.23456789"), 256)
        self.assertGreater(result, Decimal("0"))
        # Rounded result has at least the requested precision and is not rounded down.
        self.assertGreaterEqual(result, Decimal("1.23456789")**3 / (Decimal(256) * PI_LOWER**4))

if __name__ == "__main__":
    unittest.main()

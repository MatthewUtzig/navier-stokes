"""Unit tests for local period-error BKM transfer bounds."""
from fractions import Fraction
import unittest

from check_dss_local_period_error_to_bkm_transfer import (
    local_period_error_bkm_bounds,
    sqrt_upper,
)


class LocalPeriodErrorBkmTests(unittest.TestCase):
    def inputs(self, **overrides):
        values = dict(
            mass_lower=Fraction(1, 10),
            gradient_operator_l2_squared_upper=Fraction(2),
            period=Fraction(3, 5),
            radius=2,
            period_error_upper=Fraction(1, 1000),
            periods=4,
            sqrt_scale=10**6,
        )
        values.update(overrides)
        return values

    def test_sqrt_upper_is_outward(self):
        for value in (Fraction(0), Fraction(1, 4), Fraction(3, 2),
                      Fraction(88, 21), Fraction(1234567, 891011)):
            q = sqrt_upper(value, scale=10**6)
            self.assertGreaterEqual(q * q, value)
            if value > 0:
                self.assertLess((q - Fraction(1, 10**6)) ** 2, value)

    def test_positive_local_period_error_is_admissible(self):
        result = local_period_error_bkm_bounds(**self.inputs())
        self.assertGreater(result["per_period_bkm_lower"], 0)
        self.assertEqual(
            result["total_bkm_lower"],
            4 * result["per_period_bkm_lower"],
        )

    def test_zero_error_recovers_full_phase_mass(self):
        result = local_period_error_bkm_bounds(
            **self.inputs(period_error_upper=Fraction(0), periods=1)
        )
        self.assertEqual(
            result["residual_margin_lower"],
            result["profile_phase_mass_lower"],
        )

    def test_error_budget_subtracts_linearly(self):
        first = local_period_error_bkm_bounds(
            **self.inputs(period_error_upper=Fraction(1, 1000))
        )
        second = local_period_error_bkm_bounds(
            **self.inputs(period_error_upper=Fraction(1, 2000))
        )
        self.assertGreater(
            second["per_period_bkm_lower"],
            first["per_period_bkm_lower"],
        )
        self.assertEqual(
            second["residual_margin_lower"] - first["residual_margin_lower"],
            Fraction(1, 2000),
        )

    def test_rejects_error_at_or_above_certified_profile_mass(self):
        qg = sqrt_upper(Fraction(6), scale=10**6)
        threshold = Fraction(1, 10) / qg
        with self.assertRaisesRegex(ValueError, "exhausts"):
            local_period_error_bkm_bounds(
                **self.inputs(period_error_upper=threshold)
            )

    def test_rejects_negative_error(self):
        with self.assertRaisesRegex(ValueError, "nonnegative"):
            local_period_error_bkm_bounds(
                **self.inputs(period_error_upper=Fraction(-1, 100))
            )

    def test_rejects_mass_above_period_enstrophy_cap(self):
        with self.assertRaisesRegex(ValueError, "exceeds"):
            local_period_error_bkm_bounds(
                **self.inputs(mass_lower=Fraction(4))
            )

    def test_rejects_nonpositive_mass(self):
        with self.assertRaisesRegex(ValueError, "must be positive"):
            local_period_error_bkm_bounds(
                **self.inputs(mass_lower=Fraction(0))
            )

    def test_rejects_invalid_radius(self):
        with self.assertRaisesRegex(ValueError, "radius must"):
            local_period_error_bkm_bounds(**self.inputs(radius=0))

    def test_rejects_invalid_period_count(self):
        with self.assertRaisesRegex(ValueError, "periods must"):
            local_period_error_bkm_bounds(**self.inputs(periods=0))

    def test_rejects_nonpositive_period(self):
        with self.assertRaisesRegex(ValueError, "period must"):
            local_period_error_bkm_bounds(
                **self.inputs(period=Fraction(0))
            )


if __name__ == "__main__":
    unittest.main()

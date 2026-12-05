"""Unit tests for exact-rational weak-profile BKM transfer checks."""

from fractions import Fraction
import unittest

from check_dss_weak_profile_to_bkm_transfer import (
    scalar_phase_average_square_check,
    sqrt_upper,
    weak_profile_bkm_bounds,
)


class WeakProfileBkmTransferTests(unittest.TestCase):
    def test_sqrt_upper_is_outward(self):
        for value in (
            Fraction(0),
            Fraction(1, 4),
            Fraction(3, 2),
            Fraction(88, 21),
            Fraction(1234567, 891011),
        ):
            q = sqrt_upper(value, scale=10**6)
            self.assertGreaterEqual(q * q, value)
            if value > 0:
                self.assertLess((q - Fraction(1, 10**6)) ** 2, value)

    def test_valid_rational_bkm_certificate(self):
        result = weak_profile_bkm_bounds(
            mass_lower=Fraction(1, 10),
            gradient_operator_l2_squared_upper=Fraction(2),
            period=Fraction(3, 5),
            radius=2,
            late_tracking_error_upper=Fraction(1, 1000),
            periods=4,
            sqrt_scale=10**6,
        )
        self.assertGreater(result["per_period_bkm_lower"], 0)
        self.assertEqual(
            result["total_bkm_lower"],
            4 * result["per_period_bkm_lower"],
        )
        self.assertLessEqual(Fraction(1, 1000), result["tracking_tolerance"])

    def test_per_period_bound_is_conservative(self):
        mass = Fraction(1, 10)
        gradient_bound = Fraction(2)
        radius = 2
        result = weak_profile_bkm_bounds(
            mass_lower=mass,
            gradient_operator_l2_squared_upper=gradient_bound,
            period=Fraction(3, 5),
            radius=radius,
            late_tracking_error_upper=Fraction(0),
            sqrt_scale=10**6,
        )
        exact_rational_squared_upper = (
            mass * mass
            / (
                4
                * 3
                * gradient_bound
                * Fraction(88 * radius**3, 21)
            )
        )
        self.assertLessEqual(
            result["per_period_bkm_lower"] ** 2,
            exact_rational_squared_upper,
        )

    def test_rejects_mass_above_enstrophy_period_cap(self):
        with self.assertRaisesRegex(ValueError, "mass lower bound exceeds"):
            weak_profile_bkm_bounds(
                mass_lower=Fraction(4),
                gradient_operator_l2_squared_upper=Fraction(2),
                period=Fraction(3, 5),
                radius=2,
                late_tracking_error_upper=Fraction(0),
            )

    def test_rejects_tracking_error_above_threshold(self):
        with self.assertRaisesRegex(ValueError, "tracking error exceeds"):
            weak_profile_bkm_bounds(
                mass_lower=Fraction(1, 10),
                gradient_operator_l2_squared_upper=Fraction(2),
                period=Fraction(3, 5),
                radius=2,
                late_tracking_error_upper=Fraction(1, 10),
            )

    def test_rejects_invalid_radius(self):
        with self.assertRaisesRegex(ValueError, "radius must"):
            weak_profile_bkm_bounds(
                mass_lower=Fraction(1, 10),
                gradient_operator_l2_squared_upper=Fraction(2),
                period=Fraction(3, 5),
                radius=0,
                late_tracking_error_upper=Fraction(0),
            )

    def test_scalar_phase_average_inequality(self):
        caps = (Fraction(1), Fraction(7, 3), Fraction(10))
        for cap in caps:
            for numerator in range(0, 11):
                value = cap * Fraction(numerator, 10)
                self.assertTrue(scalar_phase_average_square_check(value, cap))

    def test_two_level_profile_is_sharp(self):
        # e(s)=M on a fraction alpha of one period and zero elsewhere.
        # Then (integral sqrt(e))^2 = A^2/M exactly.
        alpha = Fraction(2, 5)
        period = Fraction(3)
        cap = Fraction(7, 3)
        mass = alpha * period * cap
        phase_average_squared = alpha**2 * period**2 * cap
        lower_bound_squared = mass**2 / cap
        self.assertEqual(phase_average_squared, lower_bound_squared)

    def test_operator_to_hilbert_schmidt_factor_three(self):
        # For each column c_j, |c_j| <= ||G||_op. Therefore
        # ||G||_HS^2 = sum_j |c_j|^2 <= 3 ||G||_op^2.
        columns = (
            (Fraction(1), Fraction(2), Fraction(0)),
            (Fraction(0), Fraction(1, 2), Fraction(3)),
            (Fraction(2), Fraction(0), Fraction(1)),
        )
        column_norms_squared = [
            sum(component * component for component in column)
            for column in columns
        ]
        hs_squared = sum(column_norms_squared)
        self.assertLessEqual(hs_squared, 3 * max(column_norms_squared))


if __name__ == "__main__":
    unittest.main()

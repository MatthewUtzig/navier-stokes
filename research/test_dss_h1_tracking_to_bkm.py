"""Regression tests for exact-rational DSS tracking-to-BKM arithmetic."""

from fractions import Fraction
import unittest

from research.check_dss_h1_tracking_to_bkm import (
    bkm_per_period_lower,
    complete_periods_lower_bound,
    divfree_curl_error_period_upper,
    h83_supremum_power18_lower,
    log_lower_bound,
    profile_mass_lower_from_peak,
    volume_root_upper,
)


class DSSH1TrackingToBKMTests(unittest.TestCase):
    def test_peak_and_tail_produce_local_profile_mass(self):
        radius, half_width, mass = profile_mass_lower_from_peak(
            Fraction(23), Fraction(100), Fraction(1, 3), Fraction(10)
        )
        # The radius uses the spatial-decay constant C=10, not the
        # time-derivative bound L=100.
        requirement = (
            Fraction(128 * 22, 7) * Fraction(10) ** 2 / Fraction(23) ** 2
        )
        self.assertGreaterEqual(Fraction(radius), requirement)
        self.assertLess(Fraction(radius - 1), requirement)
        self.assertEqual(half_width, Fraction(23, 200))
        self.assertEqual(mass, Fraction(529, 400))

    def test_zero_time_derivative_uses_period_lower_bound(self):
        radius, half_width, mass = profile_mass_lower_from_peak(
            Fraction(23), Fraction(0), Fraction(1, 3), Fraction(10)
        )
        self.assertEqual(half_width, Fraction(1, 6))
        self.assertEqual(mass, Fraction(23, 12))
        self.assertGreaterEqual(radius, 1)

    def test_ball_volume_upper_bound(self):
        for radius in (1, 2, 5, 20):
            q = volume_root_upper(radius)
            self.assertGreaterEqual(
                Fraction(q * q),
                Fraction(88 * radius ** 3, 21),
            )

    def test_divfree_hodge_identity_sharpens_period_error_budget(self):
        exact = divfree_curl_error_period_upper(
            Fraction(2), Fraction(1, 3), Fraction(1, 100)
        )
        old_coarse = Fraction(3, 2) * exact
        self.assertEqual(exact, Fraction(1, 150))
        self.assertEqual(old_coarse, Fraction(1, 100))
        self.assertEqual(exact / old_coarse, Fraction(2, 3))
        self.assertEqual(
            bkm_per_period_lower(Fraction(1, 10), 2, exact),
            Fraction(1, 120),
        )

    def test_fourier_hodge_symbol_identity_exact(self):
        def dot(x, y):
            return sum(a * b for a, b in zip(x, y))

        def cross(x, y):
            return (
                x[1] * y[2] - x[2] * y[1],
                x[2] * y[0] - x[0] * y[2],
                x[0] * y[1] - x[1] * y[0],
            )

        vectors = (
            (Fraction(1), Fraction(0), Fraction(0)),
            (Fraction(1), Fraction(2), Fraction(3)),
            (Fraction(-2), Fraction(3), Fraction(1)),
            (Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(2, 3), Fraction(-5, 7), Fraction(11, 13)),
        )
        for xi in vectors:
            for a in vectors:
                lhs = dot(xi, xi) * dot(a, a)
                rhs = dot(cross(xi, a), cross(xi, a)) + dot(xi, a) ** 2
                self.assertEqual(lhs, rhs)
                if dot(xi, a) == 0:
                    self.assertEqual(dot(cross(xi, a), cross(xi, a)), lhs)

    def test_divfree_hodge_error_rejects_invalid_inputs(self):
        with self.assertRaises(ValueError):
            divfree_curl_error_period_upper(Fraction(-1), Fraction(1), Fraction(1))
        with self.assertRaises(ValueError):
            divfree_curl_error_period_upper(Fraction(1), Fraction(0), Fraction(1))
        with self.assertRaises(ValueError):
            divfree_curl_error_period_upper(Fraction(1), Fraction(1), Fraction(-1))

    def test_per_period_bkm_lower_and_error_gate(self):
        lower = bkm_per_period_lower(
            Fraction(1, 100), 2, Fraction(1, 1000)
        )
        self.assertEqual(lower, Fraction(1, 1200))
        with self.assertRaises(ValueError):
            bkm_per_period_lower(
                Fraction(1, 100), 2, Fraction(1, 40)
            )

    def test_h83_floor_and_tau_scaling(self):
        bkm = Fraction(1, 600)
        tau = Fraction(1, 10_000)
        k_upper = Fraction(1)
        first = h83_supremum_power18_lower(
            bkm, tau, Fraction(1), k_upper
        )
        second = h83_supremum_power18_lower(
            bkm, tau / 2, Fraction(1), k_upper
        )
        self.assertGreater(first, 0)
        self.assertEqual(second / first, Fraction(2 ** 19))

    def test_h83_period_count_scaling(self):
        one = bkm_per_period_lower(
            Fraction(1, 100), 2, Fraction(1, 1000)
        )
        two = 2 * one
        first = h83_supremum_power18_lower(
            one, Fraction(1, 100), Fraction(1), Fraction(1)
        )
        second = h83_supremum_power18_lower(
            two, Fraction(1, 100), Fraction(1), Fraction(1)
        )
        self.assertEqual(second / first, Fraction(2 ** 20))

    def test_log_lower_bound_and_phase_safe_period_count(self):
        log4_lower = log_lower_bound(Fraction(4), terms=8)
        self.assertGreater(log4_lower, Fraction(138, 100))
        self.assertLess(log4_lower, Fraction(139, 100))
        # L/S >= L_lower/S_upper, and an arbitrary phase can lose one cell.
        self.assertEqual(
            complete_periods_lower_bound(log4_lower, Fraction(1, 2)),
            1,
        )
        self.assertEqual(
            complete_periods_lower_bound(log4_lower, Fraction(1, 3)),
            3,
        )
        self.assertEqual(
            complete_periods_lower_bound(Fraction(2), Fraction(1)),
            1,
        )
        self.assertEqual(
            complete_periods_lower_bound(Fraction(199, 100), Fraction(1)),
            0,
        )

    def test_period_count_rejects_invalid_bounds(self):
        with self.assertRaises(ValueError):
            log_lower_bound(Fraction(1), terms=8)
        with self.assertRaises(ValueError):
            log_lower_bound(Fraction(4), terms=0)
        with self.assertRaises(ValueError):
            complete_periods_lower_bound(Fraction(-1), Fraction(1))
        with self.assertRaises(ValueError):
            complete_periods_lower_bound(Fraction(1), Fraction(0))

    def test_invalid_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            volume_root_upper(0)
        with self.assertRaises(ValueError):
            profile_mass_lower_from_peak(
                Fraction(0), Fraction(1), Fraction(1), Fraction(1)
            )
        with self.assertRaises(ValueError):
            bkm_per_period_lower(Fraction(0), 2, Fraction(0))
        with self.assertRaises(ValueError):
            h83_supremum_power18_lower(
                Fraction(0), Fraction(1), Fraction(1), Fraction(1)
            )


if __name__ == "__main__":
    unittest.main()

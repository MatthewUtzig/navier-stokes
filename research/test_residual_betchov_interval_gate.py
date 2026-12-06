#!/usr/bin/env python3
"""Exact-rational tests for the residual Betchov interval gate."""
import unittest
from fractions import Fraction as F

from residual_betchov_interval_gate import (
    appendix_b_profile_bounds,
    appendix_b_required_Ca_squared_lower,
    atan_bounds,
    certificate_residual_upper,
    evaluate_appendix_b_gate,
    evaluate_certificate_gate,
    evaluate_gate,
    pi_bounds,
    residual_floor_bounds,
    sqrt_bounds,
)


class RationalIntervalGateTests(unittest.TestCase):
    def test_sqrt_bounds_are_outward(self):
        for value in (F(0), F(2), F(9, 4), F(49, 16), F(100, 9)):
            lo, hi = sqrt_bounds(value, bits=96)
            self.assertLessEqual(lo * lo, value)
            self.assertGreaterEqual(hi * hi, value)
            self.assertLessEqual(hi - lo, F(1, 1 << 96))

    def test_pi_bounds_enclose_classical_rational_brackets(self):
        lo, hi = pi_bounds(terms=48)
        self.assertGreater(lo, F(333, 106))
        self.assertLess(hi, F(355, 113))
        self.assertLess(lo, hi)

    def test_atan_bounds_are_outward(self):
        for x in (F(1, 5), F(1, 239), F(1, 2)):
            lo, hi = atan_bounds(x, terms=32)
            self.assertLess(lo, hi)
            self.assertLessEqual(hi - lo, x ** 65)

    def test_cancellation_free_floor_exact_rational_case(self):
        # nu=1, eta=1/4 gives sqrt(eta^2+3nu)=7/4 exactly.
        lo, hi = residual_floor_bounds(F(1), F(1, 4), bits=96)
        exact = F(27) * (F(1) - F(1, 16)) ** 2 / (
            F(343, 64) + F(1, 4) * (F(9) - F(1, 16))
        )
        self.assertEqual(lo, exact)
        self.assertEqual(hi, exact)

    def test_near_threshold_floor_remains_positive(self):
        lo, hi = residual_floor_bounds(F(1), F(999, 1000), bits=160)
        self.assertGreater(lo, 0)
        self.assertGreaterEqual(hi, lo)
        self.assertLess(hi, F(1, 1000))

    def test_gate_rejects_peak_below_necessary_floor(self):
        result = evaluate_gate(
            nu=(F(1), F(1)),
            residual_l2=(F(0), F(0)),
            enstrophy=(F(1), F(1)),
            peak_strain=(F(1), F(1)),
        )
        self.assertEqual(result.status, "CERTIFIED_REJECT")
        self.assertLess(result.threshold_squared_lower, result.threshold_squared_upper)

    def test_gate_accepts_necessary_inequality_for_large_peak(self):
        result = evaluate_gate(
            nu=(F(1), F(1)),
            residual_l2=(F(0), F(0)),
            enstrophy=(F(1), F(1)),
            peak_strain=(F(100), F(101)),
        )
        self.assertEqual(result.status, "NECESSARY_GATE_SATISFIED")

    def test_gate_reports_overlap_as_inconclusive(self):
        result = evaluate_gate(
            nu=(F(1), F(1)),
            residual_l2=(F(0), F(0)),
            enstrophy=(F(1), F(1)),
            peak_strain=(F(1), F(100)),
        )
        self.assertEqual(result.status, "INCONCLUSIVE")

    def test_gate_refuses_outside_positive_floor_regime(self):
        result = evaluate_gate(
            nu=(F(1), F(1)),
            residual_l2=(F(2), F(2)),
            enstrophy=(F(1), F(1)),
            peak_strain=(F(100), F(100)),
        )
        self.assertEqual(result.status, "REGIME_NOT_CERTIFIED")
        self.assertIsNone(result.threshold_squared_lower)

    def test_gate_uses_enclosure_endpoints_conservatively(self):
        result = evaluate_gate(
            nu=(F(1), F(2)),
            residual_l2=(F(1, 10), F(1, 5)),
            enstrophy=(F(1), F(4)),
            peak_strain=(F(1), F(100)),
        )
        self.assertLessEqual(result.eta_lower, result.eta_upper)
        if result.threshold_squared_lower is not None:
            self.assertLessEqual(
                result.threshold_squared_lower,
                result.threshold_squared_upper,
            )


    def test_appendix_b_bounds_from_scalar_certificate_constants(self):
        enstrophy, peak = appendix_b_profile_bounds(F(1), F(1), F(10))
        self.assertEqual(enstrophy[0], F(4))
        self.assertLess(enstrophy[0], enstrophy[1])
        self.assertLessEqual(peak[0] ** 2, enstrophy[0])
        self.assertGreaterEqual(peak[1] ** 2, enstrophy[1])

    def test_appendix_b_scalar_threshold_is_exact_and_conservative(self):
        required = appendix_b_required_Ca_squared_lower(
            nu_lower=F(1),
            delta=F(1, 10),
            b_star=F(1),
            beta_norm=F(1, 10),
            epsilon=F(1),
            w_star=F(1),
        )
        self.assertIsNotNone(required)
        self.assertGreater(required, F(100))

    def test_appendix_b_scalar_threshold_declines_outside_floor_regime(self):
        required = appendix_b_required_Ca_squared_lower(
            nu_lower=F(1),
            delta=F(2),
            b_star=F(1),
            beta_norm=F(0),
            epsilon=F(1),
            w_star=F(1),
        )
        self.assertIsNone(required)

    def test_appendix_b_gate_can_reject_inconsistent_scalar_bounds(self):
        result = evaluate_appendix_b_gate(
            nu=(F(1), F(1)),
            delta=F(1, 10),
            b_star=F(1),
            beta_norm=F(1, 10),
            epsilon=F(1),
            w_star=F(1),
            C_a=F(10),
        )
        self.assertEqual(result.status, "CERTIFIED_REJECT")

    def test_certificate_residual_bound_includes_forcing_fields(self):
        upper = certificate_residual_upper(F(1, 100), F(2), F(1, 50))
        self.assertEqual(upper, F(1, 20))
        with self.assertRaises(ValueError):
            certificate_residual_upper(F(0), F(1), F(-1))

    def test_certificate_gate_uses_delta_plus_bstar_beta(self):
        result = evaluate_certificate_gate(
            nu=(F(1), F(1)),
            delta=F(1, 10),
            b_star=F(2),
            beta_norm=F(1, 10),
            enstrophy=(F(1), F(1)),
            peak_strain=(F(100), F(101)),
        )
        self.assertEqual(result.status, "NECESSARY_GATE_SATISFIED")
        self.assertLessEqual(result.eta_upper, F(3, 10))


if __name__ == "__main__":
    unittest.main()

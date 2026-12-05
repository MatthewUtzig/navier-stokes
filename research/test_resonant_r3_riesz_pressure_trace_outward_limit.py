import unittest
from fractions import Fraction as F

from check_resonant_r3_riesz_pressure_trace_outward_limit import (
    check_geometric_tail,
    check_outward_sequence,
    check_period_shift,
    infinite_tail_bound,
    outward_radius,
    inverse_radius,
)


class RieszPressureTraceOutwardLimitTests(unittest.TestCase):
    def test_outward_sequence(self):
        check_outward_sequence()
        self.assertEqual(outward_radius(F(3, 2), F(2), 4), F(81, 8))

    def test_inverse_sequence_goes_inward(self):
        self.assertEqual(inverse_radius(F(2), F(2), 4), F(1, 8))

    def test_exact_geometric_tail(self):
        check_geometric_tail()
        lam, rho, n = F(3, 2), F(2), 5
        rn = outward_radius(lam, rho, n)
        self.assertEqual(infinite_tail_bound(lam, rho, n),
                         lam / (lam - 1) / rn)

    def test_period_shift(self):
        check_period_shift()


if __name__ == "__main__":
    unittest.main()

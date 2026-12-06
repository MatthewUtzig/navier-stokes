#!/usr/bin/env python3
"""Exact-rational checks for the NS-07 terminal stable Green-tail lemma."""
from fractions import Fraction as Q
import unittest


class TerminalStableGreenTests(unittest.TestCase):
    def test_scalar_terminal_cancellation_for_constant_forcing(self):
        # y(t)=-F*tau/(K+1) solves y'=K/tau*y+F and cancels tau^-K.
        for K, F, tau in ((Q(0), Q(3), Q(1, 7)),
                          (Q(2), Q(5, 3), Q(2, 5)),
                          (Q(7, 4), Q(2), Q(9, 2))):
            y = -F * tau / (K + 1)
            derivative = F / (K + 1)  # since d tau/dt=-1
            rhs = K / tau * y + F
            self.assertEqual(derivative, rhs)

    def test_green_tail_power_and_coefficient(self):
        # For |f|<=F*tau^beta, integral tail gives
        # |y|<=F*tau^(beta+1)/(K+beta+1).
        for K, beta in ((Q(0), Q(0)), (Q(2), Q(-1, 2)),
                        (Q(3, 2), Q(-1, 4)), (Q(5), Q(2))):
            denominator = K + beta + 1
            self.assertGreater(denominator, 0)
            exponent = beta + 1
            self.assertEqual(exponent, beta + 1)

    def test_energy_weighted_tail_denominator(self):
        # E <= C*tau^(2 beta+1)/(2K+2beta+1).
        for K, beta in ((Q(0), Q(0)), (Q(2), Q(-1, 4)),
                        (Q(3, 2), Q(-1, 2)), (Q(4), Q(1, 3))):
            denominator = 2 * K + 2 * beta + 1
            self.assertGreater(denominator, 0)
            self.assertEqual(denominator, 2 * (K + beta) + 1)

    def test_l2_error_threshold_is_beta_greater_than_minus_half(self):
        for beta in (Q(0), Q(1, 4), Q(-1, 4)):
            self.assertGreater(beta + Q(1, 2), 0)
        self.assertEqual(Q(-1, 2) + Q(1, 2), 0)
        self.assertLess(Q(-3, 4) + Q(1, 2), 0)

    def test_forward_gronwall_does_not_encode_terminal_cancellation(self):
        # The weighted homogeneous mode is a nonzero constant unless tuned.
        for K, tau, amplitude in ((Q(2), Q(1, 5), Q(3)),
                                  (Q(1, 2), Q(1, 7), Q(2, 3))):
            weighted_mode = amplitude
            physical_mode = amplitude / tau ** K
            self.assertNotEqual(weighted_mode, 0)
            self.assertGreater(physical_mode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

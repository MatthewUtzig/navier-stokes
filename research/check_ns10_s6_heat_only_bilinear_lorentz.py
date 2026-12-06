#!/usr/bin/env python3
"""Exact-rational scaling checks for NS-10-S6.

These tests check exponent arithmetic used in the analytic note. They do not
numerically prove Lorentz heat-kernel inequalities or a Navier-Stokes result.
"""
from fractions import Fraction as Q
import unittest


def heat_exponent(dimension, p, q, derivative_order=0):
    """Power alpha in ||nabla^k exp(t Delta)||_{L^p -> L^q} ~ t^-alpha."""
    return Q(derivative_order, 2) + Q(dimension, 2) * (1 / p - 1 / q)


class HeatResponseExponentTests(unittest.TestCase):
    def test_five_dimensional_heat_smoothing_powers(self):
        self.assertEqual(heat_exponent(5, Q(2), Q(5)), Q(3, 4))
        self.assertEqual(heat_exponent(5, Q(2), Q(5), 1), Q(5, 4))
        self.assertEqual(heat_exponent(5, Q(1), Q(5), 1), Q(5, 2))
        self.assertEqual(heat_exponent(5, Q(5, 2), Q(5)), Q(1, 2))

    def test_both_dyadic_time_tail_pieces_decay_as_tau_minus_three_halves(self):
        early = Q(1) - heat_exponent(5, Q(1), Q(5), 1)
        late = -Q(2) + heat_exponent(5, Q(5, 2), Q(5))
        self.assertEqual(early, -Q(3, 2))
        self.assertEqual(late, -Q(3, 2))
        self.assertLess(early, -Q(1))
        self.assertLess(late, -Q(1))
        self.assertEqual(1 / (-late - 1), Q(2))  # integral from 1 to infinity

    def test_concentrated_seed_scaling(self):
        # xi_eps = eps^(-3/2) Phi(x/eps) in dimension five.
        xi_amplitude = -Q(3, 2)
        source_amplitude = 2 * xi_amplitude - 1
        source_l2 = source_amplitude + Q(5, 2)
        energy = 2 * xi_amplitude + 5
        lifted_gradient_l2 = xi_amplitude - 1 + Q(5, 2)

        self.assertEqual(source_amplitude, -Q(4))
        self.assertEqual(source_l2, -Q(3, 2))
        self.assertEqual(energy, Q(2))
        self.assertEqual(lifted_gradient_l2, Q(0))

        # eta_eps = nu^(-1) eps^(-2) H(nu t/eps^2, x/eps).
        eta_l5 = -Q(2) + Q(5, 5)
        time_measure = Q(2)
        viscosity_eta = -Q(1)
        viscosity_time = -Q(1)
        self.assertEqual(eta_l5, -Q(1))
        self.assertEqual(eta_l5 + time_measure, Q(1))
        self.assertEqual(viscosity_eta + viscosity_time, -Q(2))

    def test_drift_commutator_has_source_scaling(self):
        # Under NS scaling: d_z V has degree 2, grad(xi^2) degree 5.
        commutator_integrand = Q(2) + Q(5)
        one_time_integral = commutator_integrand - Q(2)
        self.assertEqual(one_time_integral, Q(5))
        self.assertEqual(one_time_integral, Q(5))  # same degree as d_z(xi^2)

        # The outer Duhamel time integral gives eta degree 3;
        # L^5_x contributes -1 and dt contributes -2, net scale 0.
        eta_degree = one_time_integral - Q(2)
        self.assertEqual(eta_degree, Q(3))
        self.assertEqual(eta_degree - Q(1) - Q(2), Q(0))


    def test_gaussian_profile_tail_and_lorentz_scaling(self):
        gaussian_tail_power = Q(5, 2)
        tail_integral = 1 / (2 * (gaussian_tail_power - 1))
        self.assertEqual(tail_integral, Q(1, 3))

        # The Lorentz interpolation constant is 5 + 5/4 = 25/4.
        lorentz_interpolation_constant = Q(5) + Q(5, 4)
        self.assertEqual(lorentz_interpolation_constant, Q(25, 4))

        tau = Q(7, 3)
        for s in (Q(0), tau / 2, tau):
            a = 1 + 2 * s
            b = a + 4 * (tau - s)
            self.assertEqual(b, 1 + 4 * tau - 2 * s)
            self.assertGreaterEqual(b, 1 + 2 * tau)

        # d_z exp(-|x|^2/B): amplitude B^-1/2 and L^5
        # dilation contributes B^(5/(2*5)); the Lorentz scale cancels.
        self.assertEqual(-Q(1, 2) + Q(5, 10), Q(0))


if __name__ == "__main__":
    unittest.main(verbosity=2)

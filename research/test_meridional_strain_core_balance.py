"""Regression tests for the localized meridional strain/swirl audit."""

import math
import unittest
from fractions import Fraction as Q

from verify_meridional_strain_core_balance import (
    core_swirl_residual,
    divergence_factor,
    meridional_energy_coefficient,
    required_strain,
    swirl_viscous_factor,
    vorticity_residual_dimensionless,
)


class MeridionalStrainCoreBalanceTests(unittest.TestCase):
    def test_streamfunction_field_is_divergence_free(self):
        for X in (Q(0), Q(1, 10), Q(1, 4), Q(1), Q(3, 2)):
            for Y in (Q(0), Q(1, 7), Q(1, 3), Q(1), Q(2)):
                self.assertEqual(divergence_factor(X, Y), 0)

    def test_required_strain_cancels_core_swirl_residual(self):
        alpha, beta, eta, lambda_ = Q(1, 4), Q(1, 4), Q(9, 10), Q(1)
        mu = required_strain(lambda_, eta, alpha, beta)
        self.assertEqual(core_swirl_residual(lambda_, mu, eta, alpha, beta), 0)

    def test_material_matched_core_retains_positive_viscous_residual(self):
        alpha, beta, eta = Q(1, 4), Q(1, 4), Q(9, 10)
        mu = required_strain(Q(1), eta, alpha, beta)
        lambda_material = mu * eta / 2
        self.assertEqual(
            core_swirl_residual(lambda_material, mu, eta, alpha, beta),
            swirl_viscous_factor(alpha, beta),
        )
        self.assertGreaterEqual(swirl_viscous_factor(alpha, beta), 1)

    def test_localized_strain_energy_coefficient(self):
        self.assertEqual(meridional_energy_coefficient(Q(4), Q(4)), Q(56))

    def test_pressure_free_vorticity_residual_is_nonzero_and_odd(self):
        ks = kh = kr = kl = 4.0
        lam = 1.0
        alpha, beta = 1.0 / kr, 1.0 / kl
        eta = math.exp(-1.0 / (ks * ks))
        C = 1.0 - 2.0 * alpha**4 + 2.0 * alpha**2 + beta**2
        D = 1.0 - 2.0 * alpha**2
        mu = 4.0 * (lam / 2.0 + C / D) / eta
        positive = vorticity_residual_dimensionless(
            1.0, 0.5, ks, kh, kr, kl, mu, lam, 1.0
        )
        negative = vorticity_residual_dimensionless(
            1.0, -0.5, ks, kh, kr, kl, mu, lam, 1.0
        )
        midplane = vorticity_residual_dimensionless(
            1.0, 0.0, ks, kh, kr, kl, mu, lam, 1.0
        )
        self.assertGreater(abs(positive), 1.0)
        self.assertTrue(math.isclose(positive, -negative, rel_tol=1e-12))
        self.assertTrue(math.isclose(midplane, 0.0, abs_tol=1e-12))


if __name__ == "__main__":
    unittest.main()

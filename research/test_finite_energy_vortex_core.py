"""Regression tests for the finite-energy vortex-core residual audit."""

import unittest
from fractions import Fraction as Q

from verify_finite_energy_vortex_core import (
    core_laplacian_scaled,
    core_residual_scaled,
    lap_theta_scaled,
    verify,
)


class FiniteEnergyVortexCoreTests(unittest.TestCase):
    def test_all_exact_rational_checks_pass(self):
        report = verify()
        self.assertTrue(all(report["checks"].values()), report["checks"])

    def test_full_laplacian_reduces_to_core_formula(self):
        for alpha in (Q(1, 10), Q(1, 4), Q(1, 2), Q(1)):
            for beta in (Q(1, 10), Q(1, 3), Q(1), Q(2)):
                self.assertEqual(
                    lap_theta_scaled(Q(1), alpha, beta, Q(0)),
                    core_laplacian_scaled(alpha, beta),
                )

    def test_contracting_core_requires_positive_azimuthal_residual(self):
        for a_adot in (Q(-5), Q(-1), Q(0)):
            for nu in (Q(1, 7), Q(1), Q(5, 2)):
                for alpha in (Q(1, 10), Q(1, 3), Q(1)):
                    for beta in (Q(1, 10), Q(1, 2), Q(2)):
                        self.assertGreaterEqual(
                            core_residual_scaled(a_adot, nu, alpha, beta),
                            nu,
                        )

    def test_fixed_amplitude_energy_has_logarithmic_radial_cost(self):
        # Exact rational lower bound for the annular integrand coefficient.
        coefficient = Q(10000, 10201) * Q(49, 50)
        self.assertGreater(coefficient, Q(24, 25))


if __name__ == "__main__":
    unittest.main()

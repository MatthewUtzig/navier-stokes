"""Exact-rational regression for the L1 far-field pressure-kernel bound.

This checks the kernel envelope and quadratic-source algebra only; it does not
prove the Calderon-Zygmund representation or the local logarithmic estimate.
"""
from fractions import Fraction as F
import itertools
import unittest


def far_field_envelope(c0, radius, l1_mass):
    if radius <= 0 or c0 < 0 or l1_mass < 0:
        raise ValueError("expected c0 >= 0, radius > 0, and L1 mass >= 0")
    return c0 * l1_mass / radius**3


def energy_budget_far_field_envelope(c0, radius, viscosity, initial_energy):
    if radius <= 0 or viscosity <= 0 or c0 < 0 or initial_energy < 0:
        raise ValueError("expected c0 >= 0, radius > 0, viscosity > 0, energy >= 0")
    return c0 * initial_energy / (2 * viscosity * radius**3)


class TestPressureHessianFarFieldL1(unittest.TestCase):
    def test_kernel_is_uniformly_bounded_outside_radius(self):
        c0 = F(7, 3)
        radius = F(2, 5)
        masses = (F(0), F(1, 7), F(3, 2), F(11))
        sample_radii = (radius, 2 * radius, 5 * radius, 17 * radius)
        for mass, r in itertools.product(masses, sample_radii):
            pointwise = c0 * mass / r**3
            l1_envelope = far_field_envelope(c0, radius, mass)
            self.assertLessEqual(pointwise, l1_envelope)

    def test_signed_shell_sum_is_bounded_by_total_variation(self):
        c0, radius = F(5, 2), F(3, 4)
        radii = (radius, 2 * radius, 3 * radius, 9 * radius)
        signed_masses = (F(1, 3), F(-2, 5), F(7, 4), F(-1, 8))
        kernel_values = tuple(c0 / r**3 for r in radii)
        integral_bound = sum(
            abs(k * m) for k, m in zip(kernel_values, signed_masses)
        )
        total_variation = sum(abs(m) for m in signed_masses)
        self.assertLessEqual(
            integral_bound,
            far_field_envelope(c0, radius, total_variation),
        )

    def test_energy_inequality_makes_far_field_debt_time_integrable(self):
        c0, radius, viscosity, energy0 = F(3, 2), F(2, 3), F(1, 5), F(7, 4)
        bound = energy_budget_far_field_envelope(c0, radius, viscosity, energy0)
        # Any nonnegative enstrophy-time samples with total mass below E0/(2 nu)
        # are dominated by the path-uniform far-field envelope.
        samples = (F(1, 10), F(1, 8), F(1, 6), F(1, 12))
        total_dissipation = sum(samples)
        energy_budget = energy0 / (2 * viscosity)
        self.assertLessEqual(total_dissipation, energy_budget)
        path_debt = c0 * total_dissipation / radius**3
        # The analytic kernel envelope is uniform in x(t), so the same
        # estimate applies to every translated material path.
        self.assertLessEqual(path_debt, bound)

    def test_invalid_energy_budget_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            energy_budget_far_field_envelope(F(1), F(0), F(1), F(1))
        with self.assertRaises(ValueError):
            energy_budget_far_field_envelope(F(1), F(1), F(0), F(1))

    def test_pressure_source_is_l1_when_gradient_is_l2(self):
        # |tr(A^2)| <= ||A||_F^2 follows from Cauchy-Schwarz on
        # sum_ij A_ij A_ji. Check the exact algebra on rational matrices.
        matrices = (
            ((F(1), F(2), F(0)), (F(-3), F(1, 2), F(4)), (F(0), F(1), F(-2))),
            ((F(0), F(5), F(-1)), (F(2), F(0), F(3)), (F(7), F(-4), F(1))),
            ((F(2), F(0), F(0)), (F(0), F(-3), F(0)), (F(0), F(0), F(1, 5))),
        )
        for a in matrices:
            tr_a2 = sum(a[i][j] * a[j][i] for i in range(3) for j in range(3))
            frobenius_sq = sum(a[i][j] ** 2 for i in range(3) for j in range(3))
            self.assertLessEqual(abs(tr_a2), frobenius_sq)


if __name__ == "__main__":
    unittest.main(verbosity=2)

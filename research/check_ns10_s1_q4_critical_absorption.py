"""Exact algebra/exponent regressions for NS-10-S1.

These tests do not verify the PDE identities, HLS, or Sobolev theorem.
They verify the bookkeeping used after those analytic inputs are stated.
"""
from fractions import Fraction as F
import unittest


def compression_coefficients(epsilon: F) -> tuple[F, F]:
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    return 24 * (1 + epsilon), 6 * (1 + 1 / epsilon)


def local_absorption_threshold(nu: F, hls: F, sobolev_sq: F, epsilon: F) -> F:
    if min(nu, hls, sobolev_sq, epsilon) <= 0:
        raise ValueError("all parameters must be positive")
    return nu / (2 * hls * sobolev_sq * (1 + epsilon))


def scaling_exponent(field_exponent: F, p: F, dimension: F = F(5)) -> F:
    return field_exponent - dimension / p


def moving_cutoff_flux_direct(
    ur: F, uz: F, r: F, z: F, rr: F, rz: F,
    rr_dot: F, rz_dot: F, center: F, center_dot: F,
    chi_r: F, chi_z: F,
) -> F:
    """Compute chi_t + U.grad(chi) by the chain rule."""
    chi_t = -(rr_dot / rr) * r * chi_r
    chi_t += -center_dot * chi_z
    chi_t += -(rz_dot / rz) * (z - center) * chi_z
    return chi_t + ur * chi_r + uz * chi_z


def moving_cutoff_flux_relative(
    ur: F, uz: F, r: F, z: F, rr: F, rz: F,
    rr_dot: F, rz_dot: F, center: F, center_dot: F,
    chi_r: F, chi_z: F,
) -> F:
    return (ur - rr_dot * r / rr) * chi_r + (
        uz - center_dot - rz_dot * (z - center) / rz
    ) * chi_z


class Q4CriticalAbsorptionTests(unittest.TestCase):
    def test_hls_exponents_r5(self):
        self.assertEqual(1 / F(5, 3) - F(1, 5), 1 / F(5, 2))

    def test_sobolev_exponent_r5(self):
        self.assertEqual(1 / F(10, 3), F(1, 2) - F(1, 5))

    def test_weighted_product_norm_exponents(self):
        # ||eta^2 F^4||_(5/3) = ||eta F^2||_(10/3)^2.
        self.assertEqual(2 * F(5, 3), F(10, 3))
        self.assertEqual(4 * F(5, 3), F(20, 3))
        self.assertEqual(1 / F(5, 3), 2 / F(10, 3))

    def test_young_coefficients_and_threshold_cancel(self):
        for eps in (F(1, 3), F(1, 2), F(1), F(3)):
            dcoef, bcoef = compression_coefficients(eps)
            threshold = local_absorption_threshold(F(7), F(3), F(2), eps)
            self.assertEqual(dcoef * F(3) * F(2) * threshold, 12 * F(7))
            self.assertEqual(bcoef, 6 * (1 + 1 / eps))

    def test_global_threshold(self):
        # The unlocalized estimate has coefficient 12 nu - 24 C_H S_5^2 Q.
        nu, hls, sob_sq = F(5), F(7), F(11)
        qstar = nu / (2 * hls * sob_sq)
        self.assertEqual(12 * nu - 24 * hls * sob_sq * qstar, 0)
        self.assertLess(local_absorption_threshold(nu, hls, sob_sq, F(1)), qstar)

    def test_critical_scaling(self):
        # q_lambda=lambda^3 q(lambda y); div(U)_lambda=lambda^2 div(U)(lambda y).
        self.assertEqual(scaling_exponent(F(3), F(5, 3)), 0)
        self.assertEqual(scaling_exponent(F(2), F(5, 2)), 0)
        # F_lambda=lambda^2 F(lambda y): both sides of the R^5 Sobolev
        # inequality for F^2 scale as lambda^(5/2).
        self.assertEqual(scaling_exponent(F(4), F(10, 3)), F(5, 2))
        self.assertEqual(scaling_exponent(F(5), F(2)), F(5, 2))

    def test_moving_cutoff_relative_drift_identity(self):
        args = (
            F(7), F(11), F(3), F(5), F(2), F(4),
            F(1, 2), F(-1, 3), F(1), F(2),
            F(5, 7), F(-2, 3),
        )
        self.assertEqual(moving_cutoff_flux_direct(*args),
                         moving_cutoff_flux_relative(*args))

    def test_lifted_divergence_factor_two(self):
        # Insert 3D incompressibility into div_5 U.
        ur_r, ur_over_r = F(7, 5), F(2, 3)
        uz_z = -ur_r - ur_over_r
        div5 = ur_r + 3 * ur_over_r + uz_z
        self.assertEqual(div5, 2 * ur_over_r)

    def test_gaussian_solution_q4_identity(self):
        # Exact Gaussian solution of F_t + div(a*y*F) = nu Delta_5 F.
        # F=A(t) exp(-b(t)|y|^2), div(a*y)=5a.
        a, b, nu = F(1, 7), F(2, 5), F(3, 4)
        log_A_dot = -5 * a - 10 * nu * b
        b_dot = -2 * a * b - 4 * nu * b * b
        log_Z4_dot = 4 * log_A_dot - F(5, 2) * b_dot / b
        D4_over_Z4 = F(5, 2) * b
        residual = log_Z4_dot + 15 * a + 12 * nu * D4_over_Z4
        self.assertEqual(residual, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

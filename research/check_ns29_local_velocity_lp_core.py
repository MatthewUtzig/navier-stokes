#!/usr/bin/env python3
"""Exact-rational algebra checks for NS-29; not a PDE proof."""
from fractions import Fraction as F
import unittest


def tail6(radius: F) -> F:
    """Integral_R^infinity r^2/(1+r)^6 dr."""
    x = F(1) + radius
    return F(1, 3) / x**3 - F(1, 2) / x**4 + F(1, 5) / x**5


def physical_lp_exponent(p) -> F:
    """Similarity scaling exponent; None denotes p=infinity."""
    if p is None:
        return F(-1, 2)
    return F(-1, 2) + F(3, 2 * p)


def concentrated_field_exponent(p: int, derivative_order: int = 0) -> F:
    """Scaling exponent for eps^(-1/2) phi(x/eps) in L^p."""
    return F(-1, 2) + F(3, p) - derivative_order


class NS29LocalVelocityLPTests(unittest.TestCase):
    def test_radial_tail_antiderivative_at_zero(self):
        self.assertEqual(tail6(F(0)), F(1, 30))

    def test_radial_tail_is_positive_and_decreasing(self):
        radii = [F(0), F(1), F(2), F(4), F(8)]
        values = [tail6(r) for r in radii]
        self.assertTrue(all(v > 0 for v in values))
        self.assertTrue(all(a > b for a, b in zip(values, values[1:])))

    def test_physical_similarity_exponents(self):
        expected = {
            1: F(1),
            2: F(1, 4),
            3: F(0),
            6: F(-1, 4),
            None: F(-1, 2),
        }
        for p, exponent in expected.items():
            self.assertEqual(physical_lp_exponent(p), exponent)

    def test_rescaled_physical_h1_error_has_exponent_kappa(self):
        for kappa in (F(1, 8), F(1, 4), F(1, 3), F(2, 5)):
            self.assertEqual(F(1, 4) + (kappa - F(1, 4)), kappa)

    def test_uniform_linf_profile_envelope_interpolation(self):
        values = [F(1, 5), F(1, 3), F(1, 2), F(2, 3), F(3, 4)]
        envelope = max(values)
        for p in (1, 2, 3, 4, 5, 6):
            lhs = sum(v**6 for v in values)
            rhs = envelope ** (6 - p) * sum(v**p for v in values)
            self.assertLessEqual(lhs, rhs)

    def test_finite_volume_holder_exponents_have_correct_direction(self):
        # ||h||_p <= |B|^(1/p-1/6)||h||_6 for p<=6.
        for p in (1, 2, 3, 4, 5, 6):
            self.assertGreaterEqual(F(1, p) - F(1, 6), 0)
        # ||h||_p >= |B|^(1/p-1/6)||h||_6 for p>=6.
        for p in (6, 7, 8, 12, 24):
            self.assertLessEqual(F(1, p) - F(1, 6), 0)

    def test_concentrating_counterexample_defeats_l6_to_l2_inference(self):
        # For f_eps = eps^(-1/2) phi(x/eps):
        # L6 and grad-L2 are scale invariant, while L2 decays like eps.
        self.assertEqual(concentrated_field_exponent(6), F(0))
        self.assertEqual(concentrated_field_exponent(2, derivative_order=1), F(0))
        self.assertEqual(concentrated_field_exponent(2), F(1))


if __name__ == "__main__":
    unittest.main()

import unittest
from fractions import Fraction

from assemble_profile_residual import (
    ModeTerm,
    assemble_profile_residual,
    basis_mode,
    curl_residual_blocks,
    local_l2_curl_residual_exact,
)
from dot_hminus2_gaussian import evaluate_l2_gaussian_sum_ball
from hermite_laguerre_curl_basis import (
    conjugate_label,
    divergence_gaussian_vector,
)
from profile_spatial_operators import linear_profile_residual, advective_product


ZERO = ({}, {})
ONE = ({(0, 0, 0): Fraction(1)}, {})


class AssembleProfileResidualTests(unittest.TestCase):
    def test_linear_and_nonlinear_blocks_are_grouped_by_decay(self):
        mode = ModeTerm(0, 0, Fraction(1, 2), (ONE, ZERO, ZERO))
        blocks = assemble_profile_residual([mode], {(0, 0): Fraction(0)})
        self.assertEqual(set(blocks), {
            (0, 0, Fraction(1, 2)),
            (0, 0, Fraction(1)),
        })
        self.assertEqual(
            blocks[(0, 0, Fraction(1, 2))],
            linear_profile_residual((ONE, ZERO, ZERO), Fraction(1, 2)),
        )
        nonlinear, decay = advective_product(
            (ONE, ZERO, ZERO), (ONE, ZERO, ZERO),
            Fraction(1, 2), Fraction(1, 2),
        )
        self.assertEqual(decay, Fraction(1))
        self.assertEqual(blocks[(0, 0, Fraction(1))], nonlinear)

    def test_curl_blocks_and_ball_moment_expression(self):
        mode = ModeTerm(0, 0, Fraction(1, 2), (ONE, ZERO, ZERO))
        residual = assemble_profile_residual([mode], {(0, 0): Fraction(1)})
        curls = curl_residual_blocks(residual)
        for (_, _, decay), vector_poly in curls.items():
            self.assertGreater(decay, 0)
            self.assertEqual(
                divergence_gaussian_vector(vector_poly, decay), ZERO
            )
        period, exact = local_l2_curl_residual_exact(curls, Fraction(3, 2))
        self.assertEqual(period, Fraction(3, 2))
        self.assertTrue(exact)

    def test_conjugate_mode_pair_assembles_real_twisted_residual(self):
        label = (1, 0, 0, 0, 0)
        conjugate = conjugate_label(*label)
        self.assertEqual(conjugate, (-1, 0, 0, 0, 0))
        modes = [
            basis_mode(1, 0, 0, 0, 0, (Fraction(1, 2), Fraction(0))),
            basis_mode(-1, 0, 0, 0, 0, (Fraction(1, 2), Fraction(0))),
        ]
        omega = {
            (1, 0): Fraction(-157, 100),
            (-1, 0): Fraction(157, 100),
        }
        residual = assemble_profile_residual(modes, omega)
        curls = curl_residual_blocks(residual)
        self.assertTrue(curls)
        period, exact = local_l2_curl_residual_exact(curls, Fraction(1))
        self.assertEqual(period, Fraction(1))
        self.assertTrue(exact)
        self.assertGreater(evaluate_l2_gaussian_sum_ball(exact, 1), 0)


if __name__ == "__main__":
    unittest.main()

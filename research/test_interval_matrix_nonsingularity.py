"""Exact-rational regression tests for interval-matrix nonsingularity."""
from fractions import Fraction as Q
from itertools import product
import unittest

from interval_matrix_nonsingularity import certify_nonsingular


class IntervalMatrixNonsingularity(unittest.TestCase):
    def test_exact_identity(self):
        result = certify_nonsingular([[1, 0], [0, 1]])
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["q"], Q(0))
        self.assertEqual(result["weights"], (Q(1), Q(1)))

    def test_small_interval_box_around_identity(self):
        e = Q(1, 100)
        result = certify_nonsingular([[(1-e, 1+e), (-e, e)],
                                      [(-e, e), (1-e, 1+e)]])
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["q"], Q(1, 50))

    def test_nontrivial_exact_preconditioner(self):
        e = Q(1, 100)
        result = certify_nonsingular([[(2-e, 2+e), (1-e, 1+e)],
                                      [(1-e, 1+e), (2-e, 2+e)]])
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["q"], Q(1, 50))
        self.assertEqual(result["preconditioner"][0][0], Q(2, 3))

    def test_residual_encloses_every_corner_matrix(self):
        e = Q(1, 100)
        a = [[(2-e, 2+e), (1-e, 1+e)],
             [(1-e, 1+e), (2-e, 2+e)]]
        result = certify_nonsingular(a)
        r, residual = result["preconditioner"], result["residual"]
        for corner in product(*[choices for row in a for choices in row]):
            point = [corner[0:2], corner[2:4]]
            for i in range(2):
                for j in range(2):
                    value = Q(i == j) - sum(r[i][k]*point[k][j] for k in range(2))
                    self.assertLessEqual(residual[i][j][0], value)
                    self.assertLessEqual(value, residual[i][j][1])

    def test_box_containing_singular_matrix_is_not_certified(self):
        result = certify_nonsingular([[1, 0], [0, (0, 2)]])
        self.assertEqual(result["status"], "inconclusive")
        self.assertEqual(result["q"], Q(1))

    def test_singular_midpoint_is_inconclusive(self):
        result = certify_nonsingular([[1, 1], [1, 1]])
        self.assertEqual(result["status"], "inconclusive")
        self.assertIsNone(result["q"])

    def test_float_inputs_are_rejected(self):
        with self.assertRaises(TypeError):
            certify_nonsingular([[1.0]])

    def test_invalid_shape_and_reversed_interval_are_rejected(self):
        with self.assertRaises(ValueError):
            certify_nonsingular([[1, 2, 3], [4, 5, 6]])
        with self.assertRaises(ValueError):
            certify_nonsingular([[(2, 1)]])

    def test_weighted_interval_example_certifies(self):
        a = [[1, (-10, 10)], [("-1/1000", "1/1000"), 1]]
        result = certify_nonsingular(a, [100, 1])
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["q"], Q(1, 10))
        self.assertEqual(result["weights"], (Q(100), Q(1)))
        self.assertEqual(result["preconditioner"], ((Q(1), Q(0)), (Q(0), Q(1))))

    def test_same_interval_example_unweighted_is_inconclusive(self):
        a = [[1, (-10, 10)], [("-1/1000", "1/1000"), 1]]
        result = certify_nonsingular(a)
        self.assertEqual(result["status"], "inconclusive")
        self.assertEqual(result["q"], Q(10))

    def test_rejects_zero_or_negative_weights(self):
        for weights in ([0, 1], [-1, 1]):
            with self.assertRaises(ValueError):
                certify_nonsingular([[1, 0], [0, 1]], weights)

    def test_rejects_wrong_length_weights(self):
        with self.assertRaises(ValueError):
            certify_nonsingular([[1, 0], [0, 1]], [1])

    def test_rejects_float_or_bool_weights(self):
        for weights in ([1.0, 1], [True, 1]):
            with self.assertRaises(TypeError):
                certify_nonsingular([[1, 0], [0, 1]], weights)


if __name__ == "__main__":
    unittest.main(verbosity=2)

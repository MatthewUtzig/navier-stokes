"""Deterministic exact-determinant stress tests for interval nonsingularity."""
from fractions import Fraction
from itertools import product
from random import Random
import unittest

from interval_matrix_nonsingularity import certify_nonsingular


def exact_determinant(matrix):
    """Gaussian elimination over Q; no floating-point pivoting."""
    a = [list(row) for row in matrix]
    n = len(a)
    determinant = Fraction(1)
    for column in range(n):
        pivot = next((row for row in range(column, n) if a[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            a[column], a[pivot] = a[pivot], a[column]
            determinant = -determinant
        value = a[column][column]
        determinant *= value
        for row in range(column + 1, n):
            factor = a[row][column] / value
            for j in range(column + 1, n):
                a[row][j] -= factor * a[column][j]
    return determinant


class IntervalNonsingularityPropertyTests(unittest.TestCase):
    def test_certified_boxes_have_nonsingular_vertices_and_samples(self):
        rng = Random(20261205)
        radius = Fraction(1, 1000)
        checked = 0
        for order, trials in ((2, 200), (3, 40)):
            for _ in range(trials):
                midpoint = [
                    [Fraction(rng.randint(-2, 2)) for _ in range(order)]
                    for _ in range(order)
                ]
                for i in range(order):
                    midpoint[i][i] += 6
                box = [
                    [(entry - radius, entry + radius) for entry in row]
                    for row in midpoint
                ]
                receipt = certify_nonsingular(box)
                self.assertEqual(receipt["status"], "certified")
                self.assertLess(receipt["q"], 1)

                for corner in product((0, 1), repeat=order * order):
                    point = [
                        [box[i][j][corner[i * order + j]] for j in range(order)]
                        for i in range(order)
                    ]
                    self.assertNotEqual(exact_determinant(point), 0)
                    checked += 1

                for _sample in range(5):
                    point = [
                        [
                            midpoint[i][j] + Fraction(rng.randint(-1, 1), 1000)
                            for j in range(order)
                        ]
                        for i in range(order)
                    ]
                    self.assertNotEqual(exact_determinant(point), 0)
                    checked += 1

        self.assertEqual(checked, 24880)


if __name__ == "__main__":
    unittest.main(verbosity=2)

"""Regression tests for exact-rational interval reference semantics."""
from fractions import Fraction
import random
import unittest

from rational_interval_reference import (
    DyadicContext,
    Interval,
    RationalBall,
    SymmetricIntervalMatrix,
    certify_symmetric_positive_definite,
    gershgorin_lower_bound_symmetric,
    interval_matrix_multiply,
    is_dyadic,
    _dyadic_mantissa_bits,
)


class DyadicRoundingTests(unittest.TestCase):
    def test_outward_rounding_encloses_positive_and_negative_rationals(self):
        values = (
            Fraction(7, 3),
            Fraction(-7, 3),
            Fraction(1, 10),
            Fraction(-1, 10),
            Fraction(1234567, 8191),
            Fraction(-1234567, 8191),
        )
        for precision in (2, 3, 8, 16, 32, 128):
            ctx = DyadicContext(precision)
            for value in values:
                lower = ctx.round_down(value)
                upper = ctx.round_up(value)
                self.assertLessEqual(lower, value)
                self.assertGreaterEqual(upper, value)
                self.assertTrue(is_dyadic(lower))
                self.assertTrue(is_dyadic(upper))
                self.assertLessEqual(_dyadic_mantissa_bits(lower), precision)
                self.assertLessEqual(_dyadic_mantissa_bits(upper), precision)

    def test_nearest_rounding_uses_ties_to_even(self):
        ctx = DyadicContext(2)
        self.assertEqual(ctx.round_nearest(Fraction(5, 4)), Fraction(1, 1))
        self.assertEqual(ctx.round_nearest(Fraction(7, 4)), Fraction(2, 1))
        self.assertEqual(ctx.round_nearest(Fraction(-5, 4)), Fraction(-1, 1))
        self.assertEqual(ctx.round_nearest(Fraction(-7, 4)), Fraction(-2, 1))

    def test_sqrt_rounding_brackets_exact_square_roots(self):
        for precision in (2, 4, 8, 16, 64):
            ctx = DyadicContext(precision)
            for value in (Fraction(1, 3), Fraction(2, 1), Fraction(3, 7), Fraction(25, 9)):
                lower = ctx.sqrt_down(value)
                upper = ctx.sqrt_up(value)
                self.assertLessEqual(lower * lower, value)
                self.assertGreaterEqual(upper * upper, value)
                self.assertTrue(is_dyadic(lower))
                self.assertTrue(is_dyadic(upper))


class IntervalOperationTests(unittest.TestCase):
    def setUp(self):
        self.ctx = DyadicContext(32)

    def test_add_sub_mul_div_enclose_exact_ranges(self):
        a = Interval(Fraction(-3, 2), Fraction(5, 4))
        b = Interval(Fraction(1, 3), Fraction(7, 4))

        added = a.add(b, self.ctx)
        self.assertLessEqual(added.lo, a.lo + b.lo)
        self.assertGreaterEqual(added.hi, a.hi + b.hi)

        subtracted = a.sub(b, self.ctx)
        self.assertLessEqual(subtracted.lo, a.lo - b.hi)
        self.assertGreaterEqual(subtracted.hi, a.hi - b.lo)

        multiplied = a.mul(b, self.ctx)
        products = (a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi)
        self.assertLessEqual(multiplied.lo, min(products))
        self.assertGreaterEqual(multiplied.hi, max(products))

        divisor = Interval(Fraction(2, 3), Fraction(5, 2))
        quotient = a.div(divisor, self.ctx)
        quotients = (a.lo/divisor.lo, a.lo/divisor.hi, a.hi/divisor.lo, a.hi/divisor.hi)
        self.assertLessEqual(quotient.lo, min(quotients))
        self.assertGreaterEqual(quotient.hi, max(quotients))

    def test_division_rejects_zero_containing_denominator(self):
        with self.assertRaises(ZeroDivisionError):
            Interval(Fraction(1), Fraction(2)).div(
                Interval(Fraction(-1, 2), Fraction(3, 2)), self.ctx
            )

    def test_square_and_absolute_value_across_zero(self):
        value = Interval(Fraction(-2), Fraction(3))
        squared = value.square(self.ctx)
        absolute = value.abs(self.ctx)
        self.assertLessEqual(squared.lo, Fraction(0))
        self.assertGreaterEqual(squared.hi, Fraction(9))
        self.assertEqual(absolute.lo, Fraction(0))
        self.assertGreaterEqual(absolute.hi, Fraction(3))

    def test_sqrt_interval_encloses_endpoints(self):
        value = Interval(Fraction(1, 7), Fraction(7, 3))
        root = value.sqrt(self.ctx)
        self.assertLessEqual(root.lo * root.lo, value.lo)
        self.assertGreaterEqual(root.hi * root.hi, value.hi)

    def test_intersection_hull_and_subset(self):
        a = Interval(Fraction(0), Fraction(3))
        b = Interval(Fraction(2), Fraction(5))
        self.assertEqual(a.intersect(b), Interval(Fraction(2), Fraction(3)))
        self.assertEqual(a.hull(b), Interval(Fraction(0), Fraction(5)))
        self.assertTrue(Interval(Fraction(1), Fraction(2)).subset_of(a))

    def test_interval_serialization_round_trip(self):
        value = Interval(Fraction(-7, 16), Fraction(13, 8)).rounded(self.ctx)
        self.assertEqual(Interval.from_dict(value.to_dict()), value)


class BallAndMatrixTests(unittest.TestCase):
    def test_midpoint_radius_ball_encloses_exact_interval(self):
        ctx = DyadicContext(48)
        exact = Interval(Fraction(-7, 3), Fraction(11, 5))
        ball = RationalBall.from_interval(exact, ctx)
        self.assertTrue(ball.contains_interval(exact))
        self.assertTrue(is_dyadic(ball.midpoint))
        self.assertTrue(is_dyadic(ball.radius))
        self.assertEqual(RationalBall.from_dict(ball.to_dict()), ball)

    def test_interval_matrix_multiply_encloses_exact_product(self):
        ctx = DyadicContext(32)
        left = [
            [Interval.point(1), Interval(Fraction(0), Fraction(1, 8))],
            [Interval.point(2), Interval.point(1)],
        ]
        right = [
            [Interval.point(2), Interval.point(1)],
            [Interval.point(3), Interval.point(4)],
        ]
        product = interval_matrix_multiply(left, right, ctx)
        self.assertTrue(product[0][0].contains(Fraction(2)))
        self.assertTrue(product[0][1].contains(Fraction(1)))
        self.assertTrue(product[1][0].contains(Fraction(7)))
        self.assertTrue(product[1][1].contains(Fraction(6)))

    def test_gershgorin_positive_definiteness_certificate(self):
        off_diagonal = Interval(Fraction(-1, 4), Fraction(1, 4))
        matrix = SymmetricIntervalMatrix(
            ((Interval.point(2), off_diagonal), (Interval.point(2),))
        )
        self.assertEqual(gershgorin_lower_bound_symmetric(matrix), Fraction(7, 4))
        self.assertTrue(certify_symmetric_positive_definite(matrix))
        self.assertIs(matrix.entry(0, 1), matrix.entry(1, 0))

    def test_gershgorin_rejects_nonpositive_lower_bound(self):
        matrix = SymmetricIntervalMatrix(
            ((Interval.point(1), Interval(Fraction(0), Fraction(2))),
             (Interval.point(1),))
        )
        self.assertLessEqual(gershgorin_lower_bound_symmetric(matrix), 0)
        self.assertFalse(certify_symmetric_positive_definite(matrix))

    def test_gershgorin_rejects_independent_interval_matrix(self):
        diagonal = Interval.point(1)
        off_diagonal = Interval(Fraction(-9, 10), Fraction(9, 10))
        independent = [
            [diagonal, off_diagonal],
            [off_diagonal, diagonal],
        ]
        # The Cartesian interval box admits nonsymmetric selections too.
        nonsymmetric_selection = (
            (Fraction(1), Fraction(9, 10)),
            (Fraction(-9, 10), Fraction(1)),
        )
        self.assertTrue(off_diagonal.contains(nonsymmetric_selection[0][1]))
        self.assertTrue(off_diagonal.contains(nonsymmetric_selection[1][0]))
        self.assertNotEqual(
            nonsymmetric_selection[0][1], nonsymmetric_selection[1][0]
        )
        with self.assertRaises(TypeError):
            gershgorin_lower_bound_symmetric(independent)

        # Explicit conversion defines the intended shared-variable family.
        symmetric = SymmetricIntervalMatrix.from_full_matrix(independent)
        self.assertIs(symmetric.entry(0, 1), symmetric.entry(1, 0))

    def test_symmetric_interval_matrix_rejects_mismatched_mirrored_bounds(self):
        diagonal = Interval.point(1)
        with self.assertRaises(ValueError):
            SymmetricIntervalMatrix.from_full_matrix(
                [
                    [diagonal, Interval(Fraction(0), Fraction(1))],
                    [Interval(Fraction(0), Fraction(1, 2)), diagonal],
                ]
            )

    def test_symmetric_interval_matrix_rejects_malformed_upper_triangle(self):
        diagonal = Interval.point(1)
        with self.assertRaises(ValueError):
            SymmetricIntervalMatrix(((diagonal,), (diagonal,)))


class DeterministicPropertyTests(unittest.TestCase):
    def test_randomized_rational_operations_preserve_enclosures(self):
        rng = random.Random(0xA8B2026)
        ctx = DyadicContext(24)
        for _ in range(250):
            endpoints_a = sorted(
                Fraction(rng.randint(-50, 50), rng.randint(1, 17)) for _ in range(2)
            )
            endpoints_b = sorted(
                Fraction(rng.randint(-50, 50), rng.randint(1, 17)) for _ in range(2)
            )
            a = Interval(*endpoints_a)
            b = Interval(*endpoints_b)

            add = a.add(b, ctx)
            self.assertLessEqual(add.lo, a.lo + b.lo)
            self.assertGreaterEqual(add.hi, a.hi + b.hi)

            mul = a.mul(b, ctx)
            products = (a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi)
            self.assertLessEqual(mul.lo, min(products))
            self.assertGreaterEqual(mul.hi, max(products))

            if not b.contains_zero:
                div = a.div(b, ctx)
                quotients = (a.lo/b.lo, a.lo/b.hi, a.hi/b.lo, a.hi/b.hi)
                self.assertLessEqual(div.lo, min(quotients))
                self.assertGreaterEqual(div.hi, max(quotients))


if __name__ == "__main__":
    unittest.main(verbosity=2)

import unittest
from fractions import Fraction

from exact_rational_interval import RationalInterval


class RationalIntervalTests(unittest.TestCase):
    def test_exact_arithmetic(self):
        a = RationalInterval(Fraction(1, 3), Fraction(2, 3))
        b = RationalInterval(Fraction(1, 4), Fraction(1, 2))
        self.assertTrue((a + b).same_enclosure(RationalInterval(Fraction(7, 12), Fraction(7, 6))))
        self.assertTrue((a - b).same_enclosure(RationalInterval(Fraction(-1, 6), Fraction(5, 12))))
        self.assertTrue((a * b).same_enclosure(RationalInterval(Fraction(1, 12), Fraction(1, 3))))

    def test_division_and_negative_reciprocal(self):
        a = RationalInterval(Fraction(1, 3), Fraction(2, 3))
        self.assertTrue((a / 2).same_enclosure(RationalInterval(Fraction(1, 6), Fraction(1, 3))))
        self.assertTrue(RationalInterval(-3, -2).reciprocal().same_enclosure(
            RationalInterval(Fraction(-1, 2), Fraction(-1, 3))))

    def test_integer_powers(self):
        self.assertTrue((RationalInterval(-2, 3) ** 2).same_enclosure(RationalInterval(0, 9)))
        self.assertTrue((RationalInterval(-2, -1) ** 3).same_enclosure(RationalInterval(-8, -1)))
        self.assertTrue((RationalInterval(-2, -1) ** -1).same_enclosure(
            RationalInterval(-1, Fraction(-1, 2))))
        self.assertTrue((RationalInterval(2, 4) ** -2).same_enclosure(
            RationalInterval(Fraction(1, 16), Fraction(1, 4))))

    def test_reversed_endpoints_rejected(self):
        with self.assertRaises(ValueError):
            RationalInterval(2, 1)

    def test_float_and_bool_endpoints_rejected(self):
        with self.assertRaises(TypeError):
            RationalInterval(0.1, 0.2)
        with self.assertRaises(TypeError):
            RationalInterval(False, 1)

    def test_ambiguous_equality_and_truthiness_rejected(self):
        a = RationalInterval(0, 1)
        with self.assertRaises(TypeError):
            _ = a == RationalInterval(0, 1)
        with self.assertRaises(TypeError):
            bool(a)

    def test_float_collision_is_not_exact_equality(self):
        a = Fraction(1, 2**60)
        b = a + Fraction(1, 2**120)
        self.assertEqual(float(a), float(b))
        ia = RationalInterval.point(a)
        ib = RationalInterval.point(b)
        self.assertFalse(ia.same_enclosure(ib))
        self.assertFalse(ia.exact_point_equal(ib))

    def test_comparison_is_three_valued(self):
        a = RationalInterval(0, 1)
        overlapping = RationalInterval(Fraction(1, 2), Fraction(3, 2))
        self.assertFalse(a.definitely_lt(overlapping))
        self.assertFalse(a.definitely_le(overlapping))
        self.assertEqual(a.relation(overlapping), "overlap")
        touching = RationalInterval(1, 2)
        self.assertFalse(a.definitely_lt(touching))
        self.assertTrue(a.definitely_le(touching))
        self.assertEqual(a.relation(touching), "touching_before")
        self.assertTrue(a.definitely_lt(RationalInterval(2, 3)))
        self.assertEqual(a.relation(RationalInterval(2, 3)), "strictly_before")

    def test_division_through_zero_rejected(self):
        with self.assertRaises(ZeroDivisionError):
            RationalInterval(1, 2) / RationalInterval(-1, 1)
        with self.assertRaises(ZeroDivisionError):
            RationalInterval(-1, 1).reciprocal()

    def test_sqrt_bounds_are_outward_and_tight(self):
        x = RationalInterval(2, 3)
        y = x.sqrt(bits=128)
        self.assertLessEqual(y.lo * y.lo, x.lo)
        self.assertGreaterEqual(y.hi * y.hi, x.hi)
        step = Fraction(1, 1 << 128)
        self.assertGreater((y.lo + step) ** 2, x.lo)
        self.assertLess((y.hi - step) ** 2, x.hi)

    def test_exact_square_root_stays_exact(self):
        self.assertTrue(RationalInterval.point(4).sqrt(128).same_enclosure(
            RationalInterval.point(2)))

    def test_negative_sqrt_and_invalid_precision_rejected(self):
        with self.assertRaises(ValueError):
            RationalInterval(-1, 4).sqrt()
        with self.assertRaises(ValueError):
            RationalInterval(1, 4).sqrt(bits=0)
        with self.assertRaises(ValueError):
            RationalInterval(1, 4).sqrt(bits=True)


if __name__ == "__main__":
    unittest.main()



class FakeArbEndpoint:
    def __init__(self, mantissa, exponent, exact=True):
        self._mantissa = mantissa
        self._exponent = exponent
        self._exact = exact

    def is_exact(self):
        return self._exact

    def man_exp(self):
        if not self._exact:
            raise ValueError("inexact")
        return self._mantissa, self._exponent


class FakeArbBall:
    def __init__(self, lower, upper):
        self._lower = lower
        self._upper = upper

    def lower(self):
        return self._lower

    def upper(self):
        return self._upper


class ArbAdapterTests(unittest.TestCase):
    def test_exact_dyadic_arb_bounds_convert_without_float_loss(self):
        from exact_rational_interval import arb_ball_to_interval

        lo = FakeArbEndpoint((1 << 200) + 1, -200)
        hi = FakeArbEndpoint((1 << 201) + 3, -201)
        result = arb_ball_to_interval(FakeArbBall(lo, hi))
        self.assertEqual(result.lo, Fraction((1 << 200) + 1, 1 << 200))
        self.assertEqual(result.hi, Fraction((1 << 201) + 3, 1 << 201))

    def test_negative_dyadic_endpoint_converts_exactly(self):
        from exact_rational_interval import arb_ball_to_interval

        lo = FakeArbEndpoint(-7, -3)
        hi = FakeArbEndpoint(5, -2)
        result = arb_ball_to_interval(FakeArbBall(lo, hi))
        self.assertEqual(result.lo, Fraction(-7, 8))
        self.assertEqual(result.hi, Fraction(5, 4))

    def test_inexact_or_invalid_arb_endpoint_rejected(self):
        from exact_rational_interval import arb_ball_to_interval

        with self.assertRaises(ValueError):
            arb_ball_to_interval(FakeArbBall(
                FakeArbEndpoint(1, -1, exact=False),
                FakeArbEndpoint(2, -1),
            ))
        with self.assertRaises(ValueError):
            arb_ball_to_interval(object())



class ArbIntervalHullAdapterTests(unittest.TestCase):
    def test_overlapping_arb_endpoint_balls_use_true_exact_product_hull(self):
        from exact_rational_interval import arb_interval_product_hull

        a_lo = FakeArbBall(FakeArbEndpoint(0, 0), FakeArbEndpoint(1, 0))
        a_hi = FakeArbBall(FakeArbEndpoint(2, 0), FakeArbEndpoint(3, 0))
        b_lo = FakeArbBall(FakeArbEndpoint(1, 0), FakeArbEndpoint(2, 0))
        b_hi = FakeArbBall(FakeArbEndpoint(4, 0), FakeArbEndpoint(5, 0))
        result = arb_interval_product_hull(a_lo, a_hi, b_lo, b_hi)
        self.assertTrue(result.same_enclosure(RationalInterval(0, 15)))

    def test_arb_interval_hull_rejects_inexact_endpoint_balls(self):
        from exact_rational_interval import arb_interval_product_hull

        a_lo = FakeArbBall(FakeArbEndpoint(0, 0, exact=False), FakeArbEndpoint(1, 0))
        a_hi = FakeArbBall(FakeArbEndpoint(2, 0), FakeArbEndpoint(3, 0))
        b_lo = FakeArbBall(FakeArbEndpoint(1, 0), FakeArbEndpoint(2, 0))
        b_hi = FakeArbBall(FakeArbEndpoint(4, 0), FakeArbEndpoint(5, 0))
        with self.assertRaises(ValueError):
            arb_interval_product_hull(a_lo, a_hi, b_lo, b_hi)

[executed on device: ip-10-74-16-24 (cd32ab68-cc3e-46e0-be05-44547a6bd80d)]
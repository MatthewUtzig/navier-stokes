from fractions import Fraction as F
import unittest

def log_one_plus_bound(x: F) -> F:
    """For x >= 1, log(x) <= x - 1."""
    if x < 1:
        raise ValueError("x must be >= 1")
    return x - 1

def interior_log_bound(R: F) -> F:
    """For R >= 4, log(R/4) <= R/4 - 1."""
    if R < 4:
        raise ValueError("R must be >= 4")
    return log_one_plus_bound(R / 4)

def transport_tail_bound(r0: F) -> F:
    """For r0 >= 1, integral r(s)^-2(1+log r(s)) ds
    <= r0^-2(r0 + 1/2), using log(r0) <= r0-1.
    """
    if r0 < 1:
        raise ValueError("r0 must be >= 1")
    return (r0 + F(1, 2)) / (r0 * r0)

class TestTailAlgebra(unittest.TestCase):
    def test_log_bound_at_one(self):
        self.assertEqual(log_one_plus_bound(F(1)), F(0))
    def test_interior_log_bound_dyadic_radius(self):
        self.assertEqual(interior_log_bound(F(8)), F(1))
    def test_transport_tail_bound(self):
        self.assertEqual(transport_tail_bound(F(2)), F(5, 8))
    def test_tail_bound_decreases_for_large_radius(self):
        self.assertLess(transport_tail_bound(F(4)), transport_tail_bound(F(2)))
    def test_reject_small_radii(self):
        with self.assertRaises(ValueError):
            interior_log_bound(F(3))
        with self.assertRaises(ValueError):
            transport_tail_bound(F(1, 2))

if __name__ == "__main__":
    unittest.main(verbosity=2)

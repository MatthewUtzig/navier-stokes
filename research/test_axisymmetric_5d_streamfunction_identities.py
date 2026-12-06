"""Unit test for exact polynomial streamfunction-lift identities."""
import unittest

from check_axisymmetric_5d_streamfunction_identities import (
    check_streamfunction,
    random_phi,
)
import random


class TestExactStreamfunctionLift(unittest.TestCase):
    def test_exact_polynomial_identities(self):
        rng = random.Random(20261206)
        for _ in range(200):
            check_streamfunction(random_phi(rng))


if __name__ == "__main__":
    unittest.main(verbosity=2)

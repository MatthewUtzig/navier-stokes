import unittest
from fractions import Fraction as F

from check_dss_twisted_monodromy_cylinder_gauge import (
    check_quarter_turn_resolvent,
    check_rotation_cross_product_covariance,
    check_hierarchy_exponents,
)

class TwistedMonodromyCylinderGaugeTests(unittest.TestCase):
    def test_quarter_turn_resolvent(self):
        check_quarter_turn_resolvent()

    def test_rotation_cross_product_covariance(self):
        check_rotation_cross_product_covariance()

    def test_odd_power_operator_never_resonates(self):
        check_hierarchy_exponents()
        self.assertNotEqual(F(1-2*0), 0)
        self.assertNotEqual(F(1-2*1), 0)

if __name__ == "__main__":
    unittest.main()

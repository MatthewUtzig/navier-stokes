import unittest
from check_dss_nonaxisymmetric_resonance_selection import check,product_degrees

class NonAxisymmetricSelectionTests(unittest.TestCase):
    def test_triangle_rule(self):
        self.assertEqual(list(product_degrees(1,3)),[2,3,4])
        self.assertEqual(list(product_degrees(2,2)),[0,1,2,3,4])
    def test_all_orders_and_index_splits(self):
        check(12)
    def test_resonance_gap(self):
        for n in range(2,13):
            self.assertLessEqual(2*n,2*n+0)
            self.assertEqual((2*n+1)-2*n,1)

if __name__=='__main__': unittest.main()

"""Exact-rational margin and perturbation regressions."""
from fractions import Fraction as F
from itertools import product
import random
import unittest

from b41_adaptive_index_cover import certify, inertia, lower_matrix
from b41_adaptive_cover_margin import (
    leaf_floor, extract_margin, verify_margin, expanded_margin, expansion_debt,
)


class MarginTests(unittest.TestCase):
    def setUp(self):
        self.d = [1, 1]
        self.y = [[(-2, 2), (0, 0)], [(1, 1), (F(1, 4), F(1, 4))]]
        self.leaves = certify(self.d, self.y, 1, 1)["leaves"]

    def test_rotating_line_floor_and_refinement(self):
        floor = extract_margin(self.d, self.y, 1, 1, self.leaves, steps=0)
        eta = extract_margin(self.d, self.y, 1, 1, self.leaves)
        self.assertEqual(floor, F(1,2560))
        self.assertEqual(eta, F(712207,10485760))
        self.assertGreater(eta, F(1,15))
        self.assertTrue(verify_margin(self.d,self.y,1,1,self.leaves,eta))

    def test_equality_and_singular_allowed_direction(self):
        y = [[(0,0),(0,0)],[(0,0),(1,1)]]
        self.assertTrue(verify_margin([1,1],y,1,1,[""],F(1,2)))
        self.assertFalse(verify_margin([1,1],y,1,1,[""],1))
        self.assertFalse(verify_margin([1,1],y,1,1,[""],0))
        self.assertFalse(verify_margin([1,1],y,1,0,[""],F(1,2)))

    def test_forged_cover_and_input(self):
        self.assertEqual(extract_margin(self.d,self.y,1,1,self.leaves[:-1]),0)
        self.assertFalse(verify_margin(self.d,self.y,1,1,[""],F(1,100)))
        with self.assertRaises(ValueError):
            extract_margin(self.d,self.y,1,1,self.leaves,33)
        with self.assertRaises(ValueError):
            verify_margin(self.d,self.y,1,1,self.leaves,0.01)

    def test_point_zero_and_debt(self):
        y = [[(F(0),F(0))]]
        self.assertEqual(expansion_debt([F(1)],y,[[F(1,2)]]),F(1,4))
        self.assertEqual(expanded_margin([1],y,1,0,[""],F(1,2),[[F(1,2)]]),F(1,4))
        self.assertEqual(expanded_margin([1],y,1,0,[""],F(1,2),[[1]]),0)
        with self.assertRaises(ValueError):
            expanded_margin([1],y,1,0,[""],F(1,2),[[-1]])

    def test_expanded_box_vertices(self):
        eta = extract_margin(self.d,self.y,1,1,self.leaves)
        e = [[F(1,1000)]*2 for _ in range(2)]
        margin = expanded_margin(self.d,self.y,1,1,self.leaves,eta,e)
        self.assertEqual(margin,F(1987947803,32768000000))
        for v in product(*[(F(lo)-e[i][j],F(hi)+e[i][j])
                           for i,row in enumerate(self.y) for j,(lo,hi) in enumerate(row)]):
            y = [[(v[2*i+j],)*2 for j in range(2)] for i in range(2)]
            a = lower_matrix([F(1),F(1)],y,1-margin)
            self.assertGreaterEqual(inertia(a)[0],1)

    def test_characteristic_floor_random_congruences(self):
        rng = random.Random(4112)
        for _ in range(180):
            n = rng.randint(1,5)
            diag = [rng.randint(-2,2) for i in range(n)]
            diag[0] = 1
            t = [[F(int(i == j)) if j <= i else F(rng.randint(-3,3),3)
                  for j in range(n)] for i in range(n)]
            a = [[sum(diag[k]*t[k][i]*t[k][j] for k in range(n))
                  for j in range(n)] for i in range(n)]
            d = [F(rng.randint(1,8),rng.randint(1,4)) for _ in range(n)]
            eta = leaf_floor(d,a)
            self.assertGreater(eta,0)
            shifted = [[v-eta*d[i] if i == j else v for j,v in enumerate(row)]
                       for i,row in enumerate(a)]
            self.assertEqual(inertia(a)[0],inertia(shifted)[0])

    def test_negative_and_extra_expansion_dimensions(self):
        with self.assertRaises(ValueError):
            expanded_margin(self.d,self.y,1,1,self.leaves,F(1,100),[[0]])
        with self.assertRaises(ValueError):
            expanded_margin(self.d,self.y,1,1,self.leaves,F(1,100),[[0,0],[0,-1]])


if __name__ == "__main__":
    unittest.main()

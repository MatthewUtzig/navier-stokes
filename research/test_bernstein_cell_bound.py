import unittest
from fractions import Fraction as F
from math import comb
from bernstein_cell_bound import (
    SCHEMA, verify, power_to_bernstein, split_x, split_y, evaluate, unique_keys
)


def data(terms, threshold="0", depth=4, cells=256):
    return dict(schema=SCHEMA, terms=terms, threshold=threshold,
                max_depth=depth, max_cells=cells)


def bern_eval(b, x, y):
    m, n = len(b)-1, len(b[0])-1
    return sum(b[i][j]*comb(m,i)*x**i*(1-x)**(m-i) *
               comb(n,j)*y**j*(1-y)**(n-j)
               for i in range(m+1) for j in range(n+1))


class TestBernsteinCell(unittest.TestCase):
    def test_exact_conversion_and_subdivision(self):
        p = {(0,0):F(-2,3),(3,1):F(7,11),(1,2):F(-5,7),(0,3):F(9,4)}
        b = power_to_bernstein(p)
        left, right = split_x(b)
        ll, lu = split_y(left)
        rl, ru = split_y(right)
        for x in (F(0), F(2,7), F(1)):
            for y in (F(0), F(3,5), F(1)):
                self.assertEqual(bern_eval(b,x,y), evaluate(p,x,y))
                for c, a, d in ((ll,0,0),(lu,0,1),(rl,1,0),(ru,1,1)):
                    self.assertEqual(bern_eval(c,x,y),
                                     evaluate(p,(x+a)/2,(y+d)/2))

    def test_positive_with_negative_global_coefficient(self):
        t = [[2,0,"1"],[1,0,"-1"],[0,0,"5/16"]]
        self.assertEqual(verify(data(t, "1/16", depth=0))["status"], "INCONCLUSIVE")
        r = verify(data(t, "1/16"))
        self.assertEqual(r["status"], "CERTIFIED")
        self.assertEqual(r["lower_bound"], "1/16")
        self.assertFalse(r["full_certificate_verified"])

    def test_bivariate_strictly_positive(self):
        # (x-1/2)^2 + (y-1/2)^2 + 1/64
        t = [[2,0,"1"],[1,0,"-1"],[0,2,"1"],[0,1,"-1"],[0,0,"33/64"]]
        r = verify(data(t, "1/64"))
        self.assertEqual(r["status"], "CERTIFIED")
        self.assertEqual(r["lower_bound"], "1/64")

    def test_negative_interior(self):
        t = [[2,0,"1"],[1,0,"-1"],[0,0,"3/16"]]
        r = verify(data(t))
        self.assertEqual(r["status"], "COUNTEREXAMPLE")
        self.assertEqual(r["value"], "-1/16")
        self.assertEqual(r["point"][0], "1/2")

    def test_budget_not_success(self):
        t = [[2,0,"1"],[1,0,"-1"],[0,0,"5/16"]]
        self.assertEqual(verify(data(t,cells=1))["status"], "INCONCLUSIVE")

    def test_constants(self):
        self.assertEqual(verify(data([]))["lower_bound"], "0")
        self.assertEqual(verify(data([], "1"))["status"], "COUNTEREXAMPLE")

    def test_near_zero_exact(self):
        r = verify(data([[0,0,"-1/100000000000000000000000000000000000"]]))
        self.assertEqual(r["status"], "COUNTEREXAMPLE")

    def test_malformed(self):
        for t in ([[0,0,"2/2"]], [[0,0,1]], [[True,0,"1"]],
                  [[0,0,"1"],[0,0,"0"]], [[13,0,"1"]]):
            with self.assertRaises(ValueError):
                verify(data(t))
        with self.assertRaises(ValueError):
            verify(data([], depth=True))
        with self.assertRaises(ValueError):
            unique_keys([("x",1),("x",2)])


if __name__ == "__main__":
    unittest.main()

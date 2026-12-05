from fractions import Fraction as F
from itertools import product
import unittest
from bernstein_matrix_bound import SCHEMA, negative_witness, quadratic, verify


def data(terms, n=2, threshold="0", depth=4, cells=256):
    return dict(schema=SCHEMA,dimension=n,terms=terms,threshold=threshold,
                max_depth=depth,max_cells=cells)


class MatrixBoundTests(unittest.TestCase):
    def test_exhaustive_integer_2x2(self):
        for a,b,c in product(range(-3,4),repeat=3):
            A = ((F(a),F(b)),(F(b),F(c)))
            w = negative_witness(A)
            expected = a>=0 and c>=0 and a*c>=b*b
            self.assertEqual(w is None,expected)
            if w is not None:
                self.assertLess(quadratic(A,w),0)

    def test_positive_and_singular_psd(self):
        r = verify(data([[0,0,0,0,"2"],[0,1,0,0,"1"],
                         [1,1,0,0,"2"]],threshold="1"))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["lower_bound"],"1")
        self.assertFalse(r["upstream_mapping_verified"])
        self.assertEqual(verify(data([],n=4))["status"],"CERTIFIED")

    def test_matrix_subdivision(self):
        # P = ((x-1/2)^2+1/16) I + [[1,1],[1,1]]
        t = [[0,1,0,0,"1"]]
        for i in range(2):
            t += [[i,i,2,0,"1"],[i,i,1,0,"-1"],[i,i,0,0,"21/16"]]
        self.assertEqual(verify(data(t,threshold="1/16",depth=0))["status"],
                         "INCONCLUSIVE")
        r = verify(data(t,threshold="1/16"))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["visited"],5)

    def test_off_diagonal_zero_pivot_counterexample(self):
        r = verify(data([[0,1,0,0,"1"]]))
        self.assertEqual(r["status"],"COUNTEREXAMPLE")
        self.assertLess(F(r["shifted_quadratic"]),0)

    def test_interior_indefinite(self):
        t = [[0,0,2,0,"1"],[0,0,1,0,"-1"],[0,0,0,0,"3/16"],
             [1,1,0,0,"1"]]
        r = verify(data(t))
        self.assertEqual(r["status"],"COUNTEREXAMPLE")
        self.assertEqual(r["point"][0],"1/2")
        self.assertLess(F(r["shifted_quadratic"]),0)
        self.assertEqual(verify(data(t,cells=1))["status"],"INCONCLUSIVE")

    def test_recursive_schur_negative(self):
        A = ((F(2),F(2),F(0)),(F(2),F(2),F(1)),(F(0),F(1),F(2)))
        w = negative_witness(A)
        self.assertIsNotNone(w)
        self.assertLess(quadratic(A,w),0)

    def test_bivariate_off_diagonal(self):
        # [[2,xy],[xy,2]] >= I for x,y in [0,1].
        t = [[0,0,0,0,"2"],[1,1,0,0,"2"],[0,1,1,1,"1"]]
        self.assertEqual(verify(data(t,threshold="1"))["status"],"CERTIFIED")

    def test_bad_schema(self):
        for t in ([[1,0,0,0,"1"]],[[0,0,7,0,"1"]],
                  [[0,0,0,0,"1"],[0,0,0,0,"2"]]):
            with self.assertRaises(ValueError):
                verify(data(t))
        with self.assertRaises(ValueError):
            verify(data([],n=True))


if __name__ == "__main__":
    unittest.main()

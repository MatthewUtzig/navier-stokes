import unittest
from fractions import Fraction as F
from cell_matrix_curvature import SCHEMA, verify, curvature, parse, negative_minor

def data(terms, threshold="0", dimension=1, depth=0, cap=256):
    return dict(schema=SCHEMA,dimension=dimension,terms=terms,
                threshold=threshold,max_depth=depth,max_cells=cap)

class CurvatureTest(unittest.TestCase):
    def test_sharp_quadratic(self):
        p=data([[0,0,0,0,"5/16"],[0,0,1,0,"-1"],[0,0,2,0,"1"]],"1/16")
        self.assertEqual(verify(p)["status"],"CERTIFIED")

    def test_negative_curvature(self):
        p=data([[0,0,0,0,"1"],[0,0,2,0,"-1"]])
        self.assertEqual(verify(p)["status"],"CERTIFIED")

    def test_bilinear_matrix(self):
        p=data([[0,0,0,0,"1"],[1,1,0,0,"1"],[0,1,1,1,"1"]],dimension=2)
        self.assertEqual(verify(p)["status"],"CERTIFIED")

    def test_off_diagonal_failure(self):
        p=data([[0,0,0,0,"1"],[1,1,0,0,"1"],[0,1,0,0,"2"]],dimension=2)
        r=verify(p)
        self.assertEqual(r["status"],"COUNTEREXAMPLE")
        self.assertEqual(r["determinant"],"-3")

    def test_subdivision_and_budget(self):
        # (x-1/4)^2+1/64; coarse curvature charge is too pessimistic.
        p=data([[0,0,0,0,"5/64"],[0,0,1,0,"-1/2"],[0,0,2,0,"1"]])
        self.assertEqual(verify(p)["status"],"INCONCLUSIVE")
        p["max_depth"]=3
        self.assertEqual(verify(p)["status"],"CERTIFIED")
        p["max_cells"]=1
        self.assertEqual(verify(p)["status"],"INCONCLUSIVE")

    def test_interior_negative_found(self):
        p=data([[0,0,0,0,"3/16"],[0,0,1,0,"-1"],[0,0,2,0,"1"]],depth=3)
        r=verify(p)
        self.assertEqual(r["status"],"COUNTEREXAMPLE")
        self.assertEqual(r["determinant"],"-1/16")

    def test_local_signed_derivative(self):
        p=data([[0,0,2,0,"2"],[0,0,3,0,"-1"]])
        _,m,*_=parse(p)
        self.assertEqual(curvature(m,(F(1,2),F(1),F(0),F(1)),0),F(1))

    def test_singular_psd_and_indefinite(self):
        self.assertIsNone(negative_minor([[F(1),F(1)],[F(1),F(1)]],F(0)))
        self.assertIsNotNone(negative_minor([[F(0),F(1)],[F(1),F(0)]],F(0)))

    def test_bad_inputs(self):
        for p in (data([[0,0,0,0,"1.0"]]),data([[0,0,0,0,"1"],[0,0,0,0,"2"]]),
                  data([[0,0,True,0,"1"]]),data([],dimension=True)):
            with self.assertRaises(ValueError):
                verify(p)

if __name__=="__main__":
    unittest.main()

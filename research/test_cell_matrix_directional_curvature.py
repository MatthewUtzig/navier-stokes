from fractions import Fraction as F
import unittest
from cell_matrix_curvature import SCHEMA as BASE, verify as scalar, negative_minor, parse
from cell_matrix_directional_curvature import SCHEMA, verify, upper_curvature

def data(terms, threshold="0", dimension=2, depth=0, cap=256):
    return dict(schema=SCHEMA,dimension=dimension,terms=terms,
                threshold=threshold,max_depth=depth,max_cells=cap)

class DirectionalTest(unittest.TestCase):
    def test_protect_constant_null_direction(self):
        p=data([[0,0,0,0,"1"],[1,1,0,0,"21/16"],
                [1,1,1,0,"-1"],[1,1,2,0,"1"]],"1")
        self.assertEqual(scalar(dict(p,schema=BASE))["status"],"INCONCLUSIVE")
        self.assertEqual(verify(p)["status"],"CERTIFIED")

    def test_rotated_null_direction(self):
        # I + ((x-1/2)^2+1/16) times the all-ones rank-one matrix.
        p=data([[r,s,i,0,c] for r,s in [(0,0),(0,1),(1,1)]
                for i,c in [(0,"5/16" if r!=s else "21/16"),(1,"-1"),(2,"1")]],"1")
        self.assertEqual(scalar(dict(p,schema=BASE))["status"],"INCONCLUSIVE")
        self.assertEqual(verify(p)["status"],"CERTIFIED")

    def test_indefinite_curvature(self):
        p=data([[0,0,0,0,"1"],[0,0,1,0,"1"],[0,0,2,0,"-1"],
                [1,1,0,0,"21/16"],[1,1,1,0,"-1"],[1,1,2,0,"1"]],"1")
        self.assertEqual(verify(p)["status"],"CERTIFIED")

    def test_interior_negative(self):
        p=data([[0,0,0,0,"1"],[1,1,0,0,"3/16"],
                [1,1,1,0,"-1"],[1,1,2,0,"1"]],depth=2)
        r=verify(p)
        self.assertEqual(r["status"],"COUNTEREXAMPLE")
        self.assertEqual(r["determinant"],"-1/16")

    def test_curvature_upper_bound_at_samples(self):
        p=data([[0,0,2,1,"-2"],[0,1,2,1,"3"],[1,1,2,1,"1"],
                [0,0,3,0,"2"],[1,1,3,0,"-1"]])
        d,m,*_=parse(dict(p,schema=BASE))
        H=upper_curvature(m,d,(F(1,4),F(3,4),F(1,3),F(2,3)),0)
        for x in (F(1,4),F(1,2),F(3,4)):
            for y in (F(1,3),F(1,2),F(2,3)):
                A=[[6*2*x-4*y,6*y],[6*y,-6*x+2*y]]
                self.assertIsNone(negative_minor([[H[r][s]-A[r][s]
                                  for s in range(2)] for r in range(2)],F(0)))

    def test_budget_fails_closed(self):
        p=data([[0,0,0,0,"5/64"],[0,0,1,0,"-1/2"],[0,0,2,0,"1"]],dimension=1,depth=4,cap=1)
        self.assertEqual(verify(p)["status"],"INCONCLUSIVE")

    def test_malformed_schema(self):
        with self.assertRaises(ValueError):
            verify(dict(data([]),schema=BASE))

if __name__=="__main__":
    unittest.main()

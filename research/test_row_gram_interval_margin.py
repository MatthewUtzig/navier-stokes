import unittest
from fractions import Fraction as F
from row_gram_interval_margin import SCHEMA,verify,moment_lower,residual_upper


def term(c,i,j,a,b=None,m="0",n=None):
    return [c,i,j,str(a),str(a if b is None else b),str(m),str(m if n is None else n)]


def data(cols,rows,inv,degrees=(0,0),cell=("0","2","0","2")):
    return dict(schema=SCHEMA,cell=list(cell),label=[0,0],degrees=list(degrees),
                columns=cols,witness_rows=rows,left_inverse=inv)


class GramIntervalMarginTests(unittest.TestCase):
    def test_exact_constant_sharp(self):
        r=verify(data([[term(0,0,0,1)]],[[0,0,0]],[[["1","0"]]]))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["gram_eigenvalue_lower"],"4")

    def test_interval_constant_sharp(self):
        r=verify(data([[term(0,0,0,F(3,4),F(5,4))]],[[0,0,0]],[[["1","0"]]]))
        self.assertEqual(r["residual_inf_upper"],"1/4")
        self.assertEqual(r["gram_eigenvalue_lower"],"9/4")

    def test_complex_inverse(self):
        r=verify(data([[term(0,0,0,0,m=F(3,4),n=F(5,4))]],[[0,0,0]],
                      [[["0","-1"]]]))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["gram_eigenvalue_lower"],"9/4")

    def test_rectangular_minor_and_nonzero_moment(self):
        cols=[[term(0,0,0,1),term(1,1,0,7)],[term(0,1,0,1)]]
        rows=[[0,0,0],[0,1,0]]
        inv=[[["1","0"],["0","0"]],[["0","0"],["1","0"]]]
        r=verify(data(cols,rows,inv,degrees=(1,0)))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["moment_eigenvalue_lower"],"2/3")
        self.assertEqual(r["gram_eigenvalue_lower"],"1/3")
        # Independent exact minor of actual Gram of 1 and X.
        gamma=F(r["gram_eigenvalue_lower"])
        self.assertGreaterEqual((4-gamma)*(F(4,3)-gamma)-F(4,3)**2,0)

    def test_bad_witness_is_inconclusive_not_refutation(self):
        r=verify(data([[term(0,0,0,1)]],[[1,0,0]],[[["1","0"]]]))
        self.assertEqual(r["status"],"INCONCLUSIVE")
        self.assertEqual(r["residual_inf_upper"],"1")

    def test_moment_lower_off_axis(self):
        self.assertEqual(moment_lower(tuple(map(F,("1","3","0","2"))),0,0),8)

    def test_reject_duplicate_or_invalid_box(self):
        t=term(0,0,0,1)
        for cols in ([[t,t]],[[term(0,0,0,2,1)]]):
            with self.assertRaises(ValueError):
                verify(data(cols,[[0,0,0]],[[["1","0"]]]))
        with self.assertRaises(ValueError):
            verify(data([[t],[t]],[[0,0,0],[0,0,0]],
                        [[["1","0"],["0","0"]],[["0","0"],["1","0"]]]))

    def test_positive_lower_on_axis_degrees(self):
        for dr in range(4):
            for dz in range(4):
                self.assertGreater(moment_lower(tuple(map(F,("0","1","0","1"))),
                                                dr,dz),0)


if __name__=="__main__":
    unittest.main()

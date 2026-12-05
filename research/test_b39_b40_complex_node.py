from fractions import Fraction as F
from itertools import product
from random import Random
import unittest
from check_b39_b40_complex_node import (sqrt_bounds,cmatrix,coordinates,
    restriction,real_columns,cvector,verify_complex_node,iv)


def cdiag(d):
    return [[(x if i==j else 0,0) for j in range(len(d))] for i,x in enumerate(d)]


def diag(d):
    return [[x if i==j else 0 for j in range(len(d))] for i,x in enumerate(d)]


def coord(re,im=None,sign=1):
    return {"real":re,"imag":im,"sign":sign}


def fixture():
    return {"coords":[coord(0,1)],"factor":4,"input":cdiag([1]),
            "base":cdiag([0]),"pivot":[0],"pivot_value":[2],
            "weight":[1],"radius":[0],"input_error":[[0]],
            "front_error":[[0]],"positive_columns":[],
            "negative_columns":[[(1,0)]]}


def run(f,N=None,front=None,pivots=None,slack=None,n=2,bits=64):
    return verify_complex_node(f,global_n=n,
        reconstructed=diag([4]*n) if N is None else N,
        front=diag([0]*n) if front is None else front,
        pivots=list(range(n)) if pivots is None else pivots,
        slack=[8]*n if slack is None else slack,
        comparison_weights=[1]*n,bits=bits)


class Tests(unittest.TestCase):
    def test_exact_embedding_factor_and_multiplicity(self):
        r=run(fixture())
        self.assertTrue(r["local_bounds_verified"])
        self.assertFalse(r["global_column_injection_verified"])
        self.assertEqual(r["pivot_image"],[0,1])
        self.assertEqual(r["slack_lower"],[8,8])
        self.assertEqual(r["negative_columns"],[[(2,2),(0,0)],[(0,0),(-2,-2)]])
        self.assertEqual(r["b40_costs"],[0])

    def test_irrational_factor_projection(self):
        f=fixture()
        f["factor"]=2
        f["pivot_value"]=[3]
        f["negative_columns"]=[[(1,1)]]
        r=run(f,diag([2,2]),slack=[6,6],bits=32)
        lo,hi=r["negative_columns"][0][0]
        self.assertLessEqual(lo*lo,2)
        self.assertGreaterEqual(hi*hi,2)
        self.assertEqual(hi-lo,F(1,1<<32))
        self.assertEqual(r["negative_columns"][0][1],(lo,hi))
        self.assertEqual(r["negative_columns"][1][1],(-hi,-lo))

    def test_sqrt_bounds_exact_and_independent(self):
        rng=Random(21321205)
        for _ in range(100):
            q=F(rng.randrange(0,10000),rng.randrange(1,100))
            l,h=sqrt_bounds(q,20)
            self.assertTrue(l*l<=q<=h*h and h-l<=F(1,1<<20))
        self.assertEqual(sqrt_bounds(F(49,16)),(F(7,4),F(7,4)))
        self.assertEqual(sqrt_bounds(F(0)),(0,0))

    def test_restriction_independent_quadratic_identity(self):
        M=cmatrix([[(2,0),(3,4)],[(3,-4),(5,0)]],2)
        cs=coordinates([coord(0,1,-1),coord(1,2)],3)
        A=restriction(M,cs,3)
        for a,b,c in product(range(-2,2),repeat=3):
            x=[a,b,c]
            actual=2*(a*a+b*b)+5*(b*b+c*c)+2*(a*(3*b-4*c)-b*(4*b+3*c))
            q=sum(x[i]*A[i][j][0]*x[j] for i in range(3) for j in range(3))
            self.assertEqual(q,actual)
            self.assertEqual(A, [[(l,l) for l,h in row] for row in A])
        v=cvector([(1,2),(3,-4)],2)
        rr,ii=real_columns([v],cs,3,iv(9),64)
        self.assertEqual(rr,[(3,3),(3,3),(-12,-12)])
        self.assertEqual(ii,[(6,6),(-9,-9),(-9,-9)])

    def test_complex_magnitude_not_real_part(self):
        f={"coords":[coord(0),coord(1)],"factor":1,
           "input":[[(10,0),(3,4)],[(3,-4),(10,0)]],
           "base":cdiag([0,0]),"pivot":[0,1],"pivot_value":[10,10],
           "weight":[1,1],"radius":[5,5],"input_error":diag([0,0]),
           "front_error":diag([0,0]),"positive_columns":[],"negative_columns":[]}
        N=[[10,3],[3,10]]
        self.assertEqual(run(f,N,slack=[5,5])["b40_costs"],[5,5])
        f["radius"]=[4,4]
        with self.assertRaisesRegex(ValueError,"B.40"):
            run(f,N,slack=[5,5])

    def test_b39_lower_error_with_two_coordinate_magnitudes(self):
        f=fixture(); f["factor"]=1; f["input"]=cdiag([2])
        f["negative_columns"]=[]; f["input_error"]=[[1]]
        f["radius"]=[1]
        r=run(f,diag([F(7,4)]*2),slack=[1,1])
        self.assertEqual(r["b40_costs"],[1])
        self.assertEqual(r["b39_input_margins"],[F(6,25)]*2)
        with self.assertRaisesRegex(ValueError,"B.39"):
            run(f,diag([1,1]),slack=[1,1])

    def test_repeated_pivot_image_adds_slacks(self):
        f={"coords":[coord(0),coord(0)],"factor":1,"input":cdiag([0,2]),
           "base":cdiag([0,0]),"pivot":[0,1],"pivot_value":[0,2],
           "weight":[1,1],"radius":[1,0],"input_error":diag([0,0]),
           "front_error":diag([0,0]),"positive_columns":[],"negative_columns":[]}
        r=run(f,[[2]],n=1,slack=[1])
        self.assertEqual(r["pivot_image"],[0])
        self.assertEqual(r["slack_lower"],[1])
        with self.assertRaisesRegex(ValueError,"slack"):
            run(f,[[2]],n=1,slack=[2])

    def test_factor_interval(self):
        f=fixture(); f["factor"]=[4,9]
        r=run(f,diag([9,9]),slack=[8,8])
        self.assertEqual(r["negative_columns"],[[(2,3),(0,0)],[(0,0),(-3,-2)]])
        self.assertEqual(r["slack_lower"],[8,8])

    def test_reject_bad_coordinates_pivots_and_hermitian(self):
        f=fixture(); f["coords"]=[coord(0,0)]
        with self.assertRaisesRegex(ValueError,"coincident"):
            run(f)
        f=fixture(); f["coords"]=[coord(0,1,2)]
        with self.assertRaisesRegex(ValueError,"sign"):
            run(f)
        with self.assertRaisesRegex(ValueError,"pivot image"):
            run(fixture(),pivots=[0])
        f=fixture(); f["input"]=[[(1,1)]]
        with self.assertRaisesRegex(ValueError,"Hermitian"):
            run(f)
        f=fixture(); f["factor"]=-1
        with self.assertRaisesRegex(ValueError,"factor"):
            run(f)


if __name__=="__main__":
    unittest.main()

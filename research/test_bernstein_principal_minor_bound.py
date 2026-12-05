from fractions import Fraction as F
from itertools import product
import unittest

import bernstein_matrix_bound as direct
from bernstein_cell_bound import evaluate
import bernstein_principal_minor_bound as pm


def fixture(n, terms, threshold="0", depth=2, cells=64):
    return dict(schema=direct.SCHEMA, dimension=n,
                terms=[[*t[:4],str(t[4])] for t in terms],
                threshold=threshold,max_depth=depth,max_cells=cells)


def status(data):
    return pm.verify(data)["status"]


class TestPrincipalMinors(unittest.TestCase):
    def test_rank_one_strict_improvement(self):
        for depth in range(4):
            d = fixture(2,[(0,0,0,0,1),(0,1,1,0,1),(1,1,2,0,1)],depth=depth)
            self.assertEqual(direct.verify(d)["status"],"INCONCLUSIVE")
            result = pm.verify(d)
            self.assertEqual(result["status"],"CERTIFIED")
            self.assertEqual(result["visited"],1)

    def test_positive_threshold(self):
        d = fixture(2,[(0,0,0,0,2),(0,1,1,0,1),(1,1,0,0,1),
                       (1,1,2,0,1)],threshold="1",depth=0)
        self.assertEqual(status(d),"CERTIFIED")
        d["threshold"] = "1001/1000"
        self.assertEqual(status(d),"COUNTEREXAMPLE")

    def test_three_dimensional_gram(self):
        # v=(1,x,y); all 2x2 and 3x3 minors cancel identically.
        d = fixture(3,[(0,0,0,0,1),(0,1,1,0,1),(0,2,0,1,1),
                       (1,1,2,0,1),(1,2,1,1,1),(2,2,0,2,1)],depth=0)
        r = pm.verify(d)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["principal_minors"],7)
        n,pairs,polys,_,_ = direct.parse(d)
        self.assertEqual(pm.principal_minor(polys,(0,1,2)),{})

    def test_nonleading_minor_required(self):
        # All leading minors zero is NOT enough for PSD.
        d = fixture(3,[(1,1,0,0,-1)])
        self.assertEqual(status(d),"COUNTEREXAMPLE")

    def test_negative_determinant_witness(self):
        d = fixture(2,[(0,0,0,0,1),(0,1,0,0,2),(1,1,0,0,1)])
        r = pm.verify(d)
        self.assertEqual(r["status"],"COUNTEREXAMPLE")
        self.assertLess(F(r["shifted_quadratic"]),0)
        v = list(map(F,r["vector"]))
        self.assertEqual(v[0]**2+4*v[0]*v[1]+v[1]**2,F(r["shifted_quadratic"]))

    def test_interior_violation_and_budget(self):
        d = fixture(1,[(0,0,0,0,F(1,8)),(0,0,1,0,-1),(0,0,2,0,1)],depth=0)
        self.assertEqual(status(d),"INCONCLUSIVE")
        d["max_depth"]=1
        d["max_cells"]=1
        self.assertEqual(status(d),"INCONCLUSIVE")
        d["max_cells"]=5
        self.assertEqual(status(d),"COUNTEREXAMPLE")

    def test_subdivision_success(self):
        d = fixture(1,[(0,0,0,0,F(5,16)),(0,0,1,0,-1),(0,0,2,0,1)],depth=0)
        self.assertEqual(status(d),"INCONCLUSIVE")
        d["max_depth"]=1
        self.assertEqual(status(d),"CERTIFIED")

    def test_exact_determinant_against_independent_formula(self):
        d = fixture(3,[(0,0,1,0,2),(0,0,0,0,1),(0,1,0,1,-3),
                       (0,2,1,1,5),(1,1,2,0,4),(1,1,0,0,3),
                       (1,2,1,0,-2),(2,2,0,2,7),(2,2,0,0,2)])
        _,pairs,polys,_,_ = direct.parse(d)
        p = pm.principal_minor(polys,(0,1,2))
        for x,y in product([F(0),F(1,7),F(2,3),F(1)],repeat=2):
            a,b,c,e,f,g = [evaluate(polys[pair],x,y) for pair in pairs]
            self.assertEqual(evaluate(p,x,y),a*e*g+2*b*c*f-a*f*f-e*c*c-g*b*b)

    def test_resource_caps_and_bad_inputs(self):
        for d in [fixture(4,[]),fixture(1,[(0,0,5,0,1)]),
                  fixture(1,[(0,0,0,0,1),(0,0,0,0,2)])]:
            with self.assertRaises(ValueError):
                pm.verify(d)
        d=fixture(1,[])
        d["max_cells"]=True
        with self.assertRaises(ValueError):
            pm.verify(d)


if __name__ == "__main__":
    unittest.main()

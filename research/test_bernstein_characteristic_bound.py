from fractions import Fraction as F
from itertools import combinations,product
import unittest

import bernstein_matrix_bound as direct
import bernstein_principal_minor_bound as pm
import bernstein_characteristic_bound as char
from bernstein_cell_bound import evaluate
from test_bernstein_principal_minor_bound import fixture


class TestCharacteristic(unittest.TestCase):
    def test_strict_improvement_over_all_minors(self):
        d=fixture(2,[(0,0,0,0,F(1,9)),(0,0,1,0,F(-2,3)),
                     (0,0,2,0,1),(0,1,0,0,F(-1,3)),
                     (0,1,1,0,1),(1,1,0,0,1)],depth=0)
        for depth in range(4):
            d["max_depth"]=depth
            self.assertEqual(pm.verify(d)["status"],"INCONCLUSIVE")
            r=char.verify(d)
            self.assertEqual(r["status"],"CERTIFIED")
            self.assertEqual(r["visited"],1)

    def test_rank_one_four_by_four(self):
        v=[{(0,0):F(1)},{(0,0):F(-1,3),(1,0):F(1)},
           {(0,1):F(1)},{(1,1):F(1)}]
        # Construct upper triangle with independent convolution.
        terms=[]
        for i in range(4):
            for j in range(i,4):
                p={}
                for (a,b),c in v[i].items():
                    for (d,e),f in v[j].items():
                        key=(a+d,b+e)
                        p[key]=p.get(key,F(0))+c*f
                terms.extend((i,j,a,b,c) for (a,b),c in p.items())
        r=char.verify(fixture(4,terms,depth=0))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["characteristic_coefficients"],4)

    def test_newton_against_independent_minors(self):
        d=fixture(3,[(0,0,1,0,2),(0,0,0,0,1),(0,1,0,1,-3),
                     (0,2,1,1,5),(1,1,2,0,4),(1,1,0,0,3),
                     (1,2,1,0,-2),(2,2,0,2,7),(2,2,0,0,2)])
        n,pairs,p,_,_=direct.parse(d)
        a=[[p[tuple(sorted((i,j)))] for j in range(n)] for i in range(n)]
        e=char.characteristic_coefficients(a)
        for k in range(1,n+1):
            minors=[pm.principal_minor(p,j) for j in combinations(range(n),k)]
            for x,y in product([F(0),F(2,7),F(1)],repeat=2):
                self.assertEqual(evaluate(e[k-1],x,y),
                                 sum(evaluate(q,x,y) for q in minors))

    def test_constant_exhaustive_three_by_three(self):
        pairs=list(combinations(range(3),2))+[(i,i) for i in range(3)]
        for values in product((-1,0,1),repeat=6):
            d=fixture(3,[(i,j,0,0,c) for (i,j),c in zip(pairs,values)],depth=0)
            self.assertEqual(char.verify(d)["status"],direct.verify(d)["status"])

    def test_trace_and_determinant_not_sufficient(self):
        d=fixture(4,[(i,i,0,0,c) for i,c in enumerate((-1,-1,2,2))],depth=0)
        r=char.verify(d)
        self.assertEqual(r["status"],"COUNTEREXAMPLE")
        v=list(map(F,r["vector"]))
        self.assertEqual(sum(c*w*w for c,w in zip((-1,-1,2,2),v)),
                         F(r["shifted_quadratic"]))
        self.assertLess(F(r["shifted_quadratic"]),0)

    def test_threshold_and_degree(self):
        d=fixture(4,[(i,i,0,0,2) for i in range(4)],threshold="2",depth=0)
        self.assertEqual(char.verify(d)["status"],"CERTIFIED")
        d["threshold"]="201/100"
        self.assertEqual(char.verify(d)["status"],"COUNTEREXAMPLE")
        with self.assertRaises(ValueError):
            char.verify(fixture(4,[(0,0,4,0,1)]))

    def test_subdivision_and_budget(self):
        d=fixture(1,[(0,0,0,0,F(5,16)),(0,0,1,0,-1),(0,0,2,0,1)],depth=0)
        self.assertEqual(char.verify(d)["status"],"INCONCLUSIVE")
        d["max_depth"]=1
        d["max_cells"]=1
        self.assertEqual(char.verify(d)["status"],"INCONCLUSIVE")
        d["max_cells"]=5
        self.assertEqual(char.verify(d)["status"],"CERTIFIED")
        d["terms"][0][-1]="1/8"
        self.assertEqual(char.verify(d)["status"],"COUNTEREXAMPLE")


if __name__=="__main__":
    unittest.main()

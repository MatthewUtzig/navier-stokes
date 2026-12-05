from fractions import Fraction as F
from random import Random
import unittest
from hermitian_interval_diagonal_load import SCHEMA, verify
from hermitian_phase_interval_psd import SCHEMA as PHASE_SCHEMA, verify as phase_verify


def entry(i,j,r0,r1,m0=0,m1=0,g=None):
    return [i,j,*map(str,(r0,r1,m0,m1)),None if g is None else str(g)]


def data(n,t,threshold="0",weights=None,load=None):
    return dict(schema=SCHEMA,dimension=n,entries=t,threshold=threshold,
                weights=weights,diagonal_load=load)


class DiagonalLoadTests(unittest.TestCase):
    def test_weighted_sharp_singular_example(self):
        t=[entry(0,0,F(1,4),F(1,4)),entry(0,1,-1,1),entry(1,1,4,4)]
        self.assertEqual(verify(data(2,t))["status"],"INCONCLUSIVE")
        r=verify(data(2,t,weights=["4","1"]))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["diagonal_load"],["1/4","4"])
        self.assertEqual(verify(data(2,t,load=["1/4","4"]))["status"],"CERTIFIED")

    def test_exact_magnitude_witness_improves_l1(self):
        t=[entry(0,0,1,1),entry(0,1,F(-3,5),F(3,5),F(-4,5),F(4,5)),
           entry(1,1,1,1)]
        self.assertEqual(verify(data(2,t))["status"],"INCONCLUSIVE")
        t[1][-1]="1"
        self.assertEqual(verify(data(2,t))["status"],"CERTIFIED")
        t[1][-1]="9/10"
        with self.assertRaises(ValueError):
            verify(data(2,t))

    def test_twelve_by_twelve(self):
        t=[entry(i,j,1,1) if i==j else
           entry(i,j,F(-1,4),F(1,4)) if j==i+1 else entry(i,j,0,0)
           for i in range(12) for j in range(i,12)]
        r=verify(data(12,t,threshold="1/2"))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["diagonal_load"],["1/4"]+["1/2"]*10+["1/4"])

    def test_center_counterexample(self):
        t=[entry(0,0,1,1),entry(0,1,0,0,2,2),entry(1,1,1,1)]
        r=verify(data(2,t))
        self.assertEqual(r["status"],"BOX_COUNTEREXAMPLE")
        self.assertLess(F(r["shifted_quadratic"]),0)

    def test_indefinite_sufficient_bound_not_counterexample(self):
        t=[entry(0,0,1,1),entry(0,1,-2,2),entry(1,1,1,1)]
        r=verify(data(2,t))
        self.assertEqual(r["status"],"INCONCLUSIVE")
        self.assertFalse(r["loaded_center_psd"])
        self.assertEqual(verify(data(2,t,load=["0","0"]))["status"],"INCONCLUSIVE")

    def test_nonzero_center(self):
        t=[entry(0,0,3,4),entry(0,1,1,1,1,1),entry(1,1,3,4)]
        self.assertEqual(verify(data(2,t,threshold="1"))["status"],"CERTIFIED")

    def test_differential_against_phase_oracle(self):
        rng=Random(137)
        for _ in range(32):
            t=[]
            for i in range(3):
                for j in range(i,3):
                    if i==j:
                        a=rng.randint(1,4)
                        t.append(entry(i,j,a,a+1))
                    else:
                        a,b=sorted((rng.randint(-1,1),rng.randint(-1,1)))
                        c,d=sorted((rng.randint(-1,1),rng.randint(-1,1)))
                        t.append(entry(i,j,a,b,c,d))
            r=verify(data(3,t))
            if r["status"]=="CERTIFIED":
                phase=phase_verify(dict(schema=PHASE_SCHEMA,dimension=3,
                    entries=[e[:6] for e in t],threshold="0",max_matrices=384))
                self.assertEqual(phase["status"],"CERTIFIED")

    def test_bad_input(self):
        t=[entry(0,0,1,1),entry(0,1,-1,1),entry(1,1,1,1)]
        for kw in (dict(weights=["0","1"]),dict(load=["-1","1"]),
                   dict(weights=["1","1"],load=["1","1"])):
            with self.assertRaises(ValueError):
                verify(data(2,t,**kw))
        with self.assertRaises(ValueError):
            verify(data(2,t[:2]))


if __name__=="__main__":
    unittest.main()

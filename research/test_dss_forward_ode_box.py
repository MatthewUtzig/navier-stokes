"""Offline exact-rational ODE enclosure and downstream certificate tests."""
from fractions import Fraction as F
from math import factorial
import unittest

from dss_forward_ode_box import SCHEMA, enclose, outward
from dss_forward_monodromy_gramian import SCHEMA as GRAMIAN_SCHEMA, verify


def diag(x):
    return [[x if i == j else 0 for j in range(3)] for i in range(3)]


def point(a):
    return [[[x,x] for x in row] for row in a]


def fixture(B=None):
    return {"schema":SCHEMA,"nu":"1/4","order":12,"round_bits":64,
            "cells":[{"dt":1,"B":point(diag(1) if B is None else B)}]}


def exp_enclosure(z, p=40):
    # Independent positive scalar Taylor bounds.
    z = F(z)
    if z < 0:
        lo,hi = exp_enclosure(-z,p)
        return 1/hi,1/lo
    s = sum(z**k/factorial(k) for k in range(p+1))
    return s,s+z**(p+1)/factorial(p+1)/(1-z/(p+2))


class ForwardODETest(unittest.TestCase):
    def check(self,data,status="ENCLOSED_CONDITIONAL_ON_B_CELLS"):
        out = enclose(data)
        self.assertEqual(out["status"],status,out)
        self.assertIs(out["source_drift_verified"],False)
        self.assertIs(out["full_pde_certificate_verified"],False)
        self.assertIs(out["dispatch_authorized"],False)
        return out

    def contains(self,box,lo,hi=None):
        a,b = map(F,box)
        self.assertLessEqual(a,F(lo))
        self.assertGreaterEqual(b,F(lo if hi is None else hi))

    def test_zero_drift_nilpotent_exact(self):
        d=fixture(diag(0))
        d["cells"]=[{"dt":"1/2","B":point(diag(0))}]*2
        out=self.check(d)
        self.assertEqual(out["period"],"1")
        self.assertEqual(out["cell_tail_bounds"],["0","0"])
        self.assertEqual(out["monodromy"],[[["1","1"] if i==j else ["0","0"] for j in range(3)] for i in range(3)])
        self.assertEqual(out["forward_gramian"],out["monodromy"])

    def test_constant_expanding_drift_and_downstream_gate(self):
        out=self.check(fixture())
        ml,mh=exp_enclosure(1)
        el,eh=exp_enclosure(2)
        for i in range(3):
            self.contains(out["monodromy"][i][i],ml,mh)
            self.contains(out["forward_gramian"][i][i],(el-1)/2,(eh-1)/2)
            for j in range(3):
                if i != j:
                    self.assertEqual(out["monodromy"][i][j],["0","0"])
                    self.assertEqual(out["forward_gramian"][i][j],["0","0"])
        check=verify({"schema":GRAMIAN_SCHEMA,"monodromy":out["monodromy"],
                      "forward_gramian":out["forward_gramian"],"metric":diag(1),
                      "q":"1/7","r":8,"m":3,"c":4})
        self.assertEqual(check["status"],"CERTIFIED",check)
        self.assertIs(check["source_enclosures_verified"],False)

    def test_uncertain_diagonal_drift_contains_constant_extremes(self):
        d=fixture()
        for i in range(3):
            d["cells"][0]["B"][i][i]=[1,"11/10"]
        out=self.check(d)
        for r in (F(1),F(11,10)):
            ml,mh=exp_enclosure(r)
            el,eh=exp_enclosure(2*r)
            for i in range(3):
                self.contains(out["monodromy"][i][i],ml,mh)
                self.contains(out["forward_gramian"][i][i],(el-1)/(2*r),(eh-1)/(2*r))

    def test_negative_diagonal_drift(self):
        out=self.check(fixture(diag(-1)))
        ml,mh=exp_enclosure(-1)
        el,eh=exp_enclosure(-2)
        for i in range(3):
            self.contains(out["monodromy"][i][i],ml,mh)
            self.contains(out["forward_gramian"][i][i],(1-eh)/2,(1-el)/2)

    def test_noncommuting_shears(self):
        d=fixture()
        d["cells"]=[
            {"dt":1,"B":point([[0,1,0],[0,0,0],[0,0,0]])},
            {"dt":1,"B":point([[0,0,0],[1,0,0],[0,0,0]])},
        ]
        out=self.check(d)
        M=[[1,1,0],[1,2,0],[0,0,1]]
        Q=[[F(7,3),F(7,3),0],[F(7,3),F(14,3),0],[0,0,2]]
        for i in range(3):
            for j in range(3):
                self.contains(out["monodromy"][i][j],M[i][j])
                self.contains(out["forward_gramian"][i][j],Q[i][j])
        self.assertEqual(out["cell_tail_bounds"],["0","0"])

    def test_tail_guard(self):
        d=fixture(diag(100))
        d["order"]=2
        out=self.check(d,"INCONCLUSIVE")
        self.assertEqual(out["reason"],"tail_ratio_not_below_one")

    def test_outward_rounding_negative_and_positive(self):
        for lo,hi in [(F(-2,3),F(-1,3)),(F(-1,3),F(1,7)),(F(2,3),F(4,3))]:
            l,u=outward((lo,hi),16)
            self.assertLessEqual(l,lo)
            self.assertGreaterEqual(u,hi)
            self.assertLess(lo-l,F(1,2**16))
            self.assertLess(u-hi,F(1,2**16))

    def test_malformed_input(self):
        for key,value in [("schema","other"),("nu",0),("nu",0.25),("nu",True),
                          ("order",13),("order",True),("round_bits",15),
                          ("cells",[]),("cells",[{}]),("cells",[{"dt":0,"B":point(diag(1))}])]:
            with self.subTest(key=key,value=value):
                d=fixture()
                d[key]=value
                self.check(d,"REJECTED")
        d=fixture()
        d["cells"][0]["B"][0][0]=[2,1]
        self.check(d,"REJECTED")
        d=fixture()
        d["cells"][0]["B"][0][0]=[1.0,2]
        self.check(d,"REJECTED")

if __name__=="__main__":
    unittest.main()

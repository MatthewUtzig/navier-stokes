"""Offline exact tests for moving-center jet and forward ODE composition."""
from fractions import Fraction as F
from copy import deepcopy
import unittest
from dss_center_jet_boxes import (SCHEMA,enclose_jet,bernstein,subdivide,
                                   square_mean,uncertain_square_mean_upper)
from dss_forward_ode_box import enclose
from dss_forward_monodromy_gramian import SCHEMA as GRAMIAN_SCHEMA, verify


def zeros():
    return [[0] for _ in range(3)]


def fixture():
    return {"schema":SCHEMA,"nu":"1/4","split_depth":0,"order":12,
            "round_bits":64,"cells":[{"dt":1,"center":zeros(),
             "velocity":zeros(),"gradient":[zeros() for _ in range(3)],
             "velocity_error":[[0,0] for _ in range(3)],
             "gradient_error":[[[0,0] for _ in range(3)] for _ in range(3)]}]}


class CenterJetTest(unittest.TestCase):
    def check(self,d,status="ENCLOSED_CONDITIONAL_ON_JET_ERRORS"):
        out=enclose_jet(d)
        self.assertEqual(out["status"],status,out)
        for flag in ("source_jet_verified","full_pde_certificate_verified","dispatch_authorized"):
            self.assertIs(out[flag],False)
        return out

    def test_exact_zero_center_defect_chain(self):
        out=self.check(fixture())
        self.assertEqual(out["center_defect_mean_square_upper"],"0")
        ode=enclose(out["ode_input"])
        self.assertEqual(ode["status"],"ENCLOSED_CONDITIONAL_ON_B_CELLS")
        cert=verify({"schema":GRAMIAN_SCHEMA,"monodromy":ode["monodromy"],
                     "forward_gramian":ode["forward_gramian"],
                     "metric":[[int(i==j) for j in range(3)] for i in range(3)],
                     "q":"1/2","r":3,"m":"3/2","c":2})
        self.assertEqual(cert["status"],"CERTIFIED",cert)

    def test_center_derivative_cancels_exactly(self):
        d=fixture()
        # c(u)=u^2(1-u)^2; v=c' - c/2, h=0.
        d["cells"][0]["center"][0]=[0,0,1,-2,1]
        d["cells"][0]["velocity"][0]=[0,2,"-13/2",5,"-1/2"]
        d["split_depth"]=2
        self.assertEqual(self.check(d)["center_defect_mean_square_upper"],"0")

    def test_exact_defect_energy(self):
        d=fixture()
        d["cells"][0]["velocity"][0]=[0,1,-1]
        for depth in range(4):
            d["split_depth"]=depth
            self.assertEqual(self.check(d)["center_defect_mean_square_upper"],"1/30")
        d["cells"][0]["velocity_error"][0]=["-1/10","1/10"]
        self.assertEqual(self.check(d)["center_defect_mean_square_upper"],"23/300")

    def test_gradient_subdivision_and_trace_tightening(self):
        d=fixture()
        G=d["cells"][0]["gradient"]
        G[0][0]=[0,1,-1]
        G[1][1]=[0,-1,1]
        d["split_depth"]=1
        d["cells"][0]["gradient_error"][2][2]=[-1,1]
        out=self.check(d)
        for cell in out["ode_input"]["cells"]:
            self.assertEqual(cell["B"][0][0],["1/2","3/4"])
            self.assertEqual(cell["B"][1][1],["1/4","1/2"])
            # Correlated polynomial sum g + (-g) vanishes identically.
            self.assertEqual(cell["B"][2][2],["1/2","1/2"])
        d=fixture()
        d["cells"][0]["gradient_error"][0][0]=[-1,1]
        self.assertEqual(self.check(d)["ode_input"]["cells"][0]["B"][0][0],["1/2","1/2"])

    def test_reject_incompatible_trace_and_periodic_joins(self):
        d=fixture()
        d["cells"][0]["gradient"][0][0]=[1]
        self.check(d,"REJECTED")
        d=fixture()
        d["cells"][0]["center"][0]=[0,1]
        self.check(d,"REJECTED")
        d=fixture()
        d["cells"][0]["center"][0]=[0,1,-1]
        self.check(d,"REJECTED")
        d=fixture()
        d["cells"][0]["velocity"][0]=[0,1]
        self.check(d,"REJECTED")

    def test_physical_time_join_different_durations(self):
        d=fixture()
        a=d["cells"][0]
        a["dt"]=2
        a["center"][0]=[0,0,3,-2]
        b=deepcopy(a)
        b["dt"]=1
        b["center"][0]=[1,0,-3,2]
        d["cells"]=[a,b]
        self.check(d)
        b["center"][0]=[1,0,-2,1]
        self.check(d,"REJECTED")

    def test_bernstein_square_exact_and_error_bound(self):
        for a in ([0,1,-1],[1,-2,1],[1,-4,3],[F(-1,3),F(2,5)]):
            b=bernstein(a)
            expected=sum((x*y/F(i+j+1) for i,x in enumerate(a)
                          for j,y in enumerate(a)),F(0))
            self.assertEqual(square_mean(b),expected)
            for depth in range(3):
                cells=subdivide(b,depth)
                self.assertEqual(sum(map(square_mean,cells))/len(cells),expected)
                bound=sum(uncertain_square_mean_upper(c,(F(-1,5),F(2,5)))
                          for c in cells)/len(cells)
                for e in (F(-1,5),F(0),F(2,5)):
                    self.assertGreaterEqual(bound,expected+2*e*sum(x/F(i+1) for i,x in enumerate(a))+e*e)

    def test_malformed_and_budget(self):
        for key,value in [("split_depth",True),("split_depth",7),("nu",0),
                          ("round_bits",100),("order",13),("cells",[])]:
            with self.subTest(key=key):
                d=fixture(); d[key]=value; self.check(d,"REJECTED")
        d=fixture(); d["split_depth"]=6; d["cells"]*=2
        self.check(d,"REJECTED")
        d=fixture(); d["cells"][0]["center"][0]=[0]*10
        self.check(d,"REJECTED")
        d=fixture(); d["cells"][0]["gradient_error"][0][0]=[1,0]
        self.check(d,"REJECTED")

if __name__=="__main__":
    unittest.main()

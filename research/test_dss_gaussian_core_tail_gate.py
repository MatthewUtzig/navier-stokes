"""Offline exact tests for the conditional core/tail gate."""
from fractions import Fraction as F
from math import factorial
import unittest
from dss_center_jet_boxes import SCHEMA as JET_SCHEMA
from dss_gaussian_core_tail_gate import (SCHEMA,gate,radial_tail_upper,
                                        exterior_debt_upper,exp_minus_upper,
                                        gradient_norm_upper)


def diag(x):
    return [[x if i==j else 0 for j in range(3)] for i in range(3)]


def zeros():
    return [[0] for _ in range(3)]


def fixture():
    jet={"schema":JET_SCHEMA,"nu":"1/4","split_depth":0,"order":12,
         "round_bits":64,"cells":[{"dt":1,"center":zeros(),"velocity":zeros(),
           "gradient":[zeros() for _ in range(3)],"velocity_error":[[0,0] for _ in range(3)],
           "gradient_error":[[[0,0] for _ in range(3)] for _ in range(3)]}]}
    return {"schema":SCHEMA,"jet":jet,"metric":diag(1),"q":"3/8","r":"11/4",
            "m":"17/10","c":"7/4","noise":[1,1],"drift_rate_bounds":[[1,1]],
            "metric_eigen_bounds":[1,1],"theta":"1/2","spatial_bounds":[{
              "radius":8,"hessian_upper":0,"velocity_upper":1,"vorticity_upper":1,
              "vorticity_decay_upper":1,"energy_lower":1,"strain_upper":"1/10",
              "residual_ratio_upper":0}]}


class CoreTailTest(unittest.TestCase):
    def check(self,d,status):
        out=gate(d)
        self.assertEqual(out["status"],status,out)
        for flag in ("source_jet_verified","spatial_bounds_verified",
                     "full_pde_certificate_verified","dispatch_authorized"):
            self.assertIs(out[flag],False)
        return out

    def test_synthetic_conditional_contradiction(self):
        out=self.check(fixture(),"CONDITIONAL_CONTRADICTION")
        self.assertEqual(out["necessary_lower"],"5/8")
        self.assertGreater(F(out["contradiction_gap_lower"]),F(1,2))
        self.assertGreaterEqual(F(out["tail_over_energy_mean_upper"]),0)
        self.assertEqual(out["center_debt_upper"],"0")

    def test_no_contradiction_not_acceptance(self):
        d=fixture(); d["spatial_bounds"][0]["strain_upper"]=1
        self.check(d,"NO_CONTRADICTION_FROM_GATE")

    def test_center_defect_penalty(self):
        d=fixture();d["jet"]["cells"][0]["velocity"][0]=[0,1,-1]
        out=self.check(d,"CONDITIONAL_CONTRADICTION")
        self.assertGreaterEqual(F(out["center_debt_upper"]),F(1,60))
        self.assertLess(F(out["center_debt_upper"]),F(1,59))

    def test_core_margin_guard(self):
        d=fixture();d["spatial_bounds"][0]["hessian_upper"]=1
        self.assertEqual(self.check(d,"INCONCLUSIVE")["reason"],
                         "core_absorption_margin_not_positive")

    def test_decay_improves_tail_and_zero_cap(self):
        args=(F(1,2),F(1),F(2),F(4),F(1),F(3),F(10))
        a=exterior_debt_upper(*args,None)
        b=exterior_debt_upper(*args,F(1))
        self.assertGreater(a,b)
        self.assertGreater(b,0)
        self.assertEqual(exterior_debt_upper(*args,F(0)),0)

    def test_exact_tail_recurrence_and_exponential(self):
        for z in (F(0),F(1,2),F(4),F(30)):
            s=sum(z**k/factorial(k) for k in range(65))
            self.assertGreaterEqual(exp_minus_upper(z),1/s)
        gamma,R=F(2),F(3)
        e=exp_minus_upper(gamma*R**2)
        I=radial_tail_upper(gamma,R)
        self.assertEqual(I[0],e/(2*gamma*R))
        self.assertEqual(I[1],e/(2*gamma))
        for n in range(2,5):
            self.assertEqual(I[n],(e*R**(n-1)+(n-1)*I[n-2])/(2*gamma))

    def test_gradient_norm(self):
        B=tuple(tuple((F(1,2),F(1,2)) if i==j else (F(0),F(0))
                      for j in range(3)) for i in range(3))
        self.assertEqual(gradient_norm_upper(B),0)
        B=[list(row) for row in B]
        B[0][1]=(F(-2),F(3));B[2][1]=(F(1),F(1))
        self.assertEqual(gradient_norm_upper(B),4)

    def test_rejected_or_failed_witnesses(self):
        for key,value,status in [("theta",1,"REJECTED"),("theta",0.5,"REJECTED"),
                                 ("metric_eigen_bounds",[2,3],"INCONCLUSIVE"),
                                 ("spatial_bounds",[],"REJECTED")]:
            d=fixture();d[key]=value;self.check(d,status)
        d=fixture();d["spatial_bounds"][0]["energy_lower"]=0
        self.check(d,"REJECTED")
        d=fixture();d["spatial_bounds"][0]["vorticity_decay_upper"]=-1
        self.check(d,"REJECTED")
        d=fixture();d["drift_rate_bounds"]=[[0,"9/10"]]
        self.check(d,"INCONCLUSIVE")

if __name__=="__main__":
    unittest.main()

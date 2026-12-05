"""Exact rational periodic covariance barrier tests."""
from fractions import Fraction as F
from copy import deepcopy
from math import factorial
import unittest
from dss_forward_ode_box import SCHEMA as ODE_SCHEMA
from dss_periodic_covariance_barriers import SCHEMA,verify_period,exp_box,step


def diag(x):
    return [[x if i==j else 0 for j in range(3)] for i in range(3)]


def point(a):
    return [[[x,x] for x in row] for row in a]


def fixture():
    return {"schema":SCHEMA,
            "ode_input":{"schema":ODE_SCHEMA,"nu":"1/4","order":12,"round_bits":64,
                         "cells":[{"dt":1,"B":point(diag("1/2"))}]},
            "metric":diag(1),"q":"3/8","r":"11/4","m":"17/10","c":"7/4",
            "noise":[1,1],"drift_rate_bounds":[[1,1]]}


def independent_exp(z,p=50):
    z=F(z)
    if z<0:
        a,b=independent_exp(-z,p)
        return 1/b,1/a
    v=sum(z**k/factorial(k) for k in range(p+1))
    return v,v+z**(p+1)/factorial(p+1)/(1-z/(p+2))


class PeriodicCovarianceTest(unittest.TestCase):
    def check(self,d,status="ENCLOSED_CONDITIONAL_ON_PERIODIC_B_CELLS"):
        out=verify_period(d)
        self.assertEqual(out["status"],status,out)
        for flag in ("source_drift_verified","full_pde_certificate_verified","dispatch_authorized"):
            self.assertIs(out[flag],False)
        return out

    def contains(self,b,x,y=None):
        lo=F(b["covariance_lower_scale"])
        hi=F(b["covariance_upper_scale"])
        self.assertLessEqual(lo,x)
        self.assertGreaterEqual(hi,x if y is None else y)
        self.assertEqual(F(b["width_lower_scale"]),1/hi)
        self.assertEqual(F(b["width_upper_scale"]),1/lo)

    def test_exact_constant_covariance(self):
        out=self.check(fixture())
        self.assertEqual(out["period"],"1")
        for b in [out["basepoint"],out["whole_period"],*out["cells"]]:
            self.contains(b,F(1))
        self.assertLess(F(out["whole_period"]["covariance_upper_scale"]),F(11,10))

    def test_contracting_then_expanding_cell(self):
        d=fixture()
        d["ode_input"]["cells"]=[{"dt":"1/2","B":point(diag(-1))},
                                  {"dt":"1/2","B":point(diag(2))}]
        d.update(q="1/2",r=3,m=3,c=5,drift_rate_bounds=[[-2,-2],[4,4]])
        out=self.check(d)
        # Scalar periodic C0=(exp(2)*(1-exp(-1))/2+(exp(2)-1)/4)/(exp(1)-1).
        e1l,e1h=independent_exp(1)
        e2l,e2h=independent_exp(2)
        ql=e2l*(1-1/e1l)/2+(e2l-1)/4
        qh=e2h*(1-1/e1h)/2+(e2h-1)/4
        c0l,c0h=ql/(e1h-1),qh/(e1l-1)
        c1l=(c0l+F(1,2))/e1h-F(1,2)
        c1h=(c0h+F(1,2))/e1l-F(1,2)
        self.contains(out["basepoint"],c0l,c0h)
        for b in out["cells"]:
            self.contains(b,min(c0l,c1l),max(c0h,c1h))

    def test_nondiagonal_metric(self):
        d=fixture()
        d.update(metric=[[2,1,0],[1,2,0],[0,0,1]],noise=["1/3",1],
                 m="1/2",c=2)
        out=self.check(d)
        self.contains(out["whole_period"],F(1,3),F(1))

    def test_uncertain_rate_box(self):
        d=fixture()
        for i in range(3):
            d["ode_input"]["cells"][0]["B"][i][i]=["1/2","51/100"]
        d.update(q="2/5",r=3,m="3/2",c=2,drift_rate_bounds=[[1,"51/50"]])
        out=self.check(d)
        self.contains(out["whole_period"],F(50,51),F(1))

    def test_signed_scalar_step_and_exponential(self):
        for z in [F(-16),F(-2),F(-1,10),F(0),F(1,10),F(2),F(16)]:
            a,b=exp_box(z)
            l,u=independent_exp(z)
            self.assertLessEqual(a,l)
            self.assertGreaterEqual(b,u)
        self.assertEqual(step(F(2),F(0),F(3),F(1,2)),(F(7,2),F(7,2)))
        self.assertEqual(step(F(2),F(3),F(6),F(4)),(F(2),F(2)))

    def test_failed_rate_noise_and_basepoint_witness(self):
        for key,value,reason in [
            ("drift_rate_bounds",[[0,"9/10"]],"drift_metric_not_certified"),
            ("noise",[2,2],"noise_metric_not_certified"),
            ("q","1/4","basepoint_not_certified")]:
            d=fixture(); d[key]=value
            if key=="q": d["r"]=4
            self.assertEqual(self.check(d,"INCONCLUSIVE")["reason"],reason)

    def test_zero_rate_barrier_cell(self):
        d=fixture()
        d["ode_input"]["cells"]=[{"dt":"1/2","B":point(diag(0))},
                                  {"dt":"1/2","B":point(diag(1))}]
        d.update(q="2/5",r=3,m=2,c=3,drift_rate_bounds=[[0,0],[2,2]])
        self.check(d)

    def test_invalid_and_budget(self):
        for key,value in [("schema","bad"),("noise",[0,1]),("metric",diag(0)),
                          ("drift_rate_bounds",[]),("drift_rate_bounds",[[2,1]])]:
            d=fixture();d[key]=value; self.check(d,"REJECTED")
        d=fixture();d["drift_rate_bounds"]=[[-20,20]]
        self.assertEqual(self.check(d,"REJECTED")["reason"],"exponential_argument_budget")

if __name__=="__main__":
    unittest.main()

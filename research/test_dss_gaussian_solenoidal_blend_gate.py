"""Offline tests of the solenoidal Gaussian blend and exact minimizer."""
from fractions import Fraction as F
from itertools import product
import unittest
from test_dss_gaussian_core_tail_gate import fixture
from dss_gaussian_core_tail_gate import gate as linear_gate, exterior_debt_upper
from dss_gaussian_solenoidal_blend_gate import (
    SCHEMA,gate,choose_blend,core_cost,blended_tail,
)


def blend_fixture(w=None):
    d=fixture()
    d.update(schema=SCHEMA,dissipation_fraction=1,blend_weights=[w])
    return d


class BlendTest(unittest.TestCase):
    def check(self,d,status):
        out=gate(d)
        self.assertEqual(out["status"],status,out)
        for flag in ("source_jet_verified","spatial_bounds_verified",
                     "full_pde_certificate_verified","dispatch_authorized"):
            self.assertIs(out[flag],False)
        return out

    def test_minimizer_exact(self):
        for theta,nu,lam,g in product((F(1,4),F(1,2),F(3,4)),
                                       (F(1,10),F(1,4)),(F(1,2),F(1)),
                                       (F(0),F(1,20),F(3,10),F(1))):
            w=choose_blend(theta,nu,lam,g)
            v=core_cost(theta,nu,lam,g,w)
            for i in range(21):
                self.assertLessEqual(v,core_cost(theta,nu,lam,g,F(i,20)))
            self.assertTrue(0<=w<=1)
        self.assertEqual(choose_blend(F(1,2),F(1,4),F(1),F(3,10)),F(5,6))
        self.assertEqual(core_cost(F(1,2),F(1,4),F(1),F(3,10),F(5,6)),F(7,80))

    def test_square_identity_exact(self):
        # lambda nu d^2 + w N V d = lambda nu (d+w N V/(2 lambda nu))^2 - (w N V)^2/(4 lambda nu).
        for d,N,V,w in product((F(-2),F(0),F(3,2)),(F(-1),F(2)),
                              (F(1,2),F(2)),(F(0),F(1,3),F(1))):
            k=F(3,8)
            self.assertEqual(k*d*d+w*N*V*d,k*(d+w*N*V/(2*k))**2-(w*N*V)**2/(4*k))

    def test_zero_blend_recovers_linear_gate(self):
        a=linear_gate(fixture())
        b=self.check(blend_fixture(0),"CONDITIONAL_CONTRADICTION")
        for k in ("necessary_lower","debt_and_strain_upper","center_debt_upper",
                  "tail_over_energy_mean_upper","contradiction_gap_lower"):
            self.assertEqual(a[k],b[k])

    def test_positive_margin_when_linear_fails(self):
        a=fixture();a["spatial_bounds"][0]["hessian_upper"]="1/16"
        self.assertEqual(linear_gate(a)["status"],"INCONCLUSIVE")
        b=blend_fixture();b["spatial_bounds"][0]["hessian_upper"]="1/16"
        out=self.check(b,"CONDITIONAL_CONTRADICTION")
        self.assertGreater(F(out["cells"][0]["core_margin"]),0)
        self.assertGreater(F(out["cells"][0]["blend_weight"]),0)

    def test_tail_linear_reduction(self):
        args=(F(1),F(2),F(4),F(1),F(3),F(10),F(1))
        theta,nu,lam=F(1,2),F(1,4),F(1)
        self.assertEqual(blended_tail(theta,nu,lam,F(0),*args),
                         exterior_debt_upper(theta,*args))
        self.assertGreater(blended_tail(theta,nu,lam,F(1),*args),0)

    def test_center_defect_and_no_acceptance(self):
        d=blend_fixture(1);d["jet"]["cells"][0]["velocity"][0]=[0,1,-1]
        out=self.check(d,"CONDITIONAL_CONTRADICTION")
        self.assertGreaterEqual(F(out["center_debt_upper"]),F(1,60))
        d["spatial_bounds"][0]["strain_upper"]=1
        self.check(d,"NO_CONTRADICTION_FROM_GATE")

    def test_fail_closed_parameters(self):
        for k,v in [("dissipation_fraction",0),("dissipation_fraction",2),
                    ("blend_weights",[]),("blend_weights",[-1]),("blend_weights",[2]),
                    ("blend_weights",[True]),("theta",1)]:
            d=blend_fixture();d[k]=v;self.check(d,"REJECTED")
        d=blend_fixture();d["spatial_bounds"][0]["hessian_upper"]=100
        self.check(d,"INCONCLUSIVE")

if __name__=="__main__":
    unittest.main()

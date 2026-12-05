import copy
import unittest
from fractions import Fraction as F
from spline_polynomial_join_audit import SCHEMA as JOIN
from spline_weight_predicates_audit import POLICY, SCHEMA as WEIGHT
from chart_physical_regularity_audit import (
    SCHEMA, abs_bound, derivative, verify_physical,
)


def fixture(kind, p, L="1", t=None):
    order,d,shape,_=POLICY[kind]
    t=t or ["0","1"]
    h={"t_breaks":t,"x_breaks":["0","1"],"pieces":[[copy.deepcopy(p)] for _ in t[1:]]}
    return {"schema":SCHEMA,"L0":L,
            "weight":{"schema":WEIGHT,"kind":kind,"decay":d,
                      "central_radius":t[1] if shape=="core" else None,
                      "max_subdivision_depth":0,
                      "chart":{"schema":JOIN,"join_order":order,
                               "upper":copy.deepcopy(h),"lower":copy.deepcopy(h)}}}


class PhysicalRegularity(unittest.TestCase):
    def test_derivative_multiplicity(self):
        self.assertEqual(derivative({(3,4):F(2)},2,1),{(1,3):F(48)})

    def test_flat_auxiliary_epsilon(self):
        r=verify_physical(fixture("eps",[[0,0,"1"],[1,1,"1"]],L="2"))
        self.assertEqual(r["gradient_decay_power"],2)
        self.assertEqual(r["global_lipschitz_bound_squared"],"5/2")
        self.assertFalse(r["physical_C2_from_normalized_lemma"])
        self.assertIsNone(r["global_hessian_bound"])

    def test_flat_mu_decay(self):
        r=verify_physical(fixture("mu",[[0,0,"1"],[1,1,"1"]],L="2"))
        self.assertEqual(r["gradient_decay_power"],3)
        self.assertEqual(r["gradient_bound_squared_coefficient"],"13/2")

    def test_peer_sos_dependency_non_dyadic_zero(self):
        from spline_box_sos_audit import SCHEMA as SOS
        d=fixture("eps",[[0,0,"1"],[1,0,"-6"],[2,0,"9"]])
        # (3t-1)^2 has an exact square witness, without Bernstein subdivision.
        witness={"method":"sos","terms":[["1",0,[[0,0,"-1"],[1,0,"3"]]]]}
        d["weight"]={"schema":SOS,"weight":d["weight"],
                     "upper_witnesses":[[copy.deepcopy(witness)]],
                     "lower_witnesses":[[copy.deepcopy(witness)]]}
        r=verify_physical(d)
        self.assertEqual(r["gradient_decay_power"],2)
        self.assertFalse(r["full_certificate_verified"])
        d["weight"]["upper_witnesses"][0][0]["terms"][0][0]="2"
        with self.assertRaisesRegex(ValueError,"SOS polynomial identity"):
            verify_physical(d)

    def test_core_radial_polynomial(self):
        d=fixture("strain",[[0,0,"1"]],t=["0","1/2","1"])
        for key in ("upper","lower"):
            d["weight"]["chart"][key]["pieces"][1][0]=[
                [0,0,"7/8"],[1,0,"3/4"],[2,0,"-3/2"],[3,0,"1"]]
        r=verify_physical(d)
        self.assertTrue(r["physical_C2_from_normalized_lemma"])
        self.assertEqual(r["chart_derivative_caps"]["Pt"],"3/4")
        self.assertEqual(r["chart_derivative_caps"]["Ptt"],"3")
        self.assertEqual(r["global_lipschitz_bound_squared"],"9/256")
        self.assertEqual(r["global_hessian_bound"],"3/8")

    def test_entire_core_constant(self):
        for kind in ("strain","vorticity"):
            r=verify_physical(fixture(kind,[[0,0,"1"]]))
            self.assertEqual(r["global_lipschitz_bound_squared"],"0")
            self.assertEqual(r["global_hessian_bound"],"0")
            self.assertFalse(r["full_certificate_verified"])

    def test_origin_flat_rejection(self):
        with self.assertRaisesRegex(ValueError,"origin trace"):
            verify_physical(fixture("eps",[[0,1,"1"]]))

    def test_positive_L(self):
        for v in ("0","-1","2/4"):
            with self.assertRaises(ValueError):
                verify_physical(fixture("mu",[[0,0,"1"]],L=v))

    def test_high_degree_bound_fallback(self):
        self.assertEqual(abs_bound({(9,0):F(-2)},(F(0),F(1,2),F(0),F(1))),
                         F(1,256))

    def test_physical_mixed_hessian_at_rational_point(self):
        from itertools import combinations
        d=fixture("strain",[[0,0,"1"]],t=["0","1/2","1"])
        for key in ("upper","lower"):
            d["weight"]["chart"][key]["pieces"][1][0]=[
                [0,0,"1"],[0,2,"-1/8"],[1,2,"3/4"],[2,2,"-3/2"],[3,2,"1"]]
        report=verify_physical(d)
        # y=(3,0,4), |y|=5, L=1. All entries are exact rational numbers.
        r,t,eta=F(5),F(5,6),F(4,5)
        e=[F(3,5),F(0),F(4,5)]
        ez=[F(0),F(0),F(1)]
        a=[ez[i]-eta*e[i] for i in range(3)]
        dt=[(1-t)**2*v for v in e]
        dx=[v/r for v in a]
        delta=lambda i,j:F(int(i==j))
        Ht=[[(-2*(1-t)**3)*e[i]*e[j]+(1-t)**2/r*(delta(i,j)-e[i]*e[j])
             for j in range(3)] for i in range(3)]
        Hx=[[-(a[i]*e[j]+e[i]*a[j]+eta*(delta(i,j)-e[i]*e[j]))/r**2
             for j in range(3)] for i in range(3)]
        u=t-F(1,2)
        pt,px=3*u**2*eta**2,2*u**3*eta
        ptt,ptx,pxx=6*u*eta**2,6*u**2*eta,2*u**3
        g=[pt*dt[i]+px*dx[i] for i in range(3)]
        self.assertLessEqual(sum(v*v for v in g),
                             (1-t)**2*F(report["gradient_bound_squared_coefficient"]))
        H=[[ptt*dt[i]*dt[j]+ptx*(dt[i]*dx[j]+dx[i]*dt[j])
             +pxx*dx[i]*dx[j]+pt*Ht[i][j]+px*Hx[i][j]
             for j in range(3)] for i in range(3)]
        cap=(1-t)**2*F(report["hessian_bound_coefficient"])
        # Exact PSD check on cap*I +/- H by all principal minors.
        for sign in (-1,1):
            B=[[cap*delta(i,j)+sign*H[i][j] for j in range(3)] for i in range(3)]
            for i in range(3):
                self.assertGreaterEqual(B[i][i],0)
            for i,j in combinations(range(3),2):
                self.assertGreaterEqual(B[i][i]*B[j][j]-B[i][j]**2,0)
            det=(B[0][0]*(B[1][1]*B[2][2]-B[1][2]**2)
                 -B[0][1]*(B[1][0]*B[2][2]-B[1][2]*B[2][0])
                 +B[0][2]*(B[1][0]*B[2][1]-B[1][1]*B[2][0]))
            self.assertGreaterEqual(det,0)

    def test_exact_angular_hessian_constant(self):
        # (7/6)^2 >= 4/3; rational majorant of 2/sqrt(3).
        self.assertGreaterEqual(F(7,6)**2,F(4,3))

    def test_flat_origin_over_multiple_radial_cells(self):
        d=fixture("eps",[[0,0,"1"]],t=["0","1/2","1"])
        for key in ("upper","lower"):
            d["weight"]["chart"][key]["pieces"][1][0]=[
                [0,0,"1"],[0,1,"-1/2"],[1,1,"1"]]
        r=verify_physical(d)
        self.assertEqual(r["chart_derivative_caps"]["Ptx"],"1")
        self.assertEqual(r["gradient_decay_power"],2)


if __name__=="__main__":
    unittest.main()

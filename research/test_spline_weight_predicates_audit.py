import copy
import unittest
from fractions import Fraction as F
from spline_polynomial_join_audit import SCHEMA as JOIN
from spline_weight_predicates_audit import (
    SCHEMA, POLICY, bernstein, verify_weight,
)


def half(poly, t=None, x=None):
    t=t or ["0","1"]
    x=x or ["0","1"]
    return {"t_breaks":t,"x_breaks":x,
            "pieces":[[copy.deepcopy(poly) for _ in x[1:]] for _ in t[1:]]}


def fixture(kind="strain", p=None, t=None, depth=0):
    order, decay, shape, _=POLICY[kind]
    p=[[0,0,"1"]] if p is None else p
    t=t or ["0","1"]
    return {"schema":SCHEMA,"kind":kind,"decay":decay,
            "central_radius":t[1] if shape=="core" else None,
            "max_subdivision_depth":depth,
            "chart":{"schema":JOIN,"join_order":order,
                     "upper":half(p,t),"lower":half(p,t)}}


class WeightPredicates(unittest.TestCase):
    def test_policy_all_kinds(self):
        for kind in POLICY:
            r=verify_weight(fixture(kind))
            self.assertEqual(r["common_constant"],"1")
            self.assertFalse(r["full_certificate_verified"])
            self.assertFalse(r["upstream_mapping_verified"])

    def test_bernstein_tensor_exact(self):
        # t*x on [1/4,3/4] x [1/3,2/3]; degree (1,1).
        self.assertEqual(bernstein({(1,1):F(1)},(F(1,4),F(3,4),F(1,3),F(2,3))),
                         [[F(1,12),F(1,6)],[F(1,4),F(1,2)]])

    def test_mixed_higher_degree_reconstruction(self):
        from math import comb
        p={(0,0):F(2,7),(3,1):F(-5,11),(1,2):F(7,13),(3,2):F(1,3)}
        a,b,c,d=F(1,5),F(3,4),F(1,7),F(5,6)
        B=bernstein(p,(a,b,c,d))
        for s in (F(0),F(1,3),F(2,3),F(1)):
            for z in (F(0),F(1,4),F(3,4),F(1)):
                t,x=a+(b-a)*s,c+(d-c)*z
                original=sum(v*t**i*x**j for (i,j),v in p.items())
                reconstructed=sum(B[k][l]*comb(3,k)*s**k*(1-s)**(3-k)
                                  *comb(2,l)*z**l*(1-z)**(2-l)
                                  for k in range(4) for l in range(3))
                self.assertEqual(original,reconstructed)
                self.assertLessEqual(min(map(min,B)),original)
                self.assertLessEqual(original,max(map(max,B)))

    def test_strain_core_C2(self):
        d=fixture(t=["0","1/2","1"])
        p=[[0,0,"7/8"],[1,0,"3/4"],[2,0,"-3/2"],[3,0,"1"]]
        # 1+(t-1/2)^3 outside core, smoothly joined.
        for name in ("upper","lower"):
            d["chart"][name]["pieces"][1][0]=p
        self.assertEqual(verify_weight(d)["certified_lower_bound"],"1")

    def test_core_not_constant(self):
        with self.assertRaisesRegex(ValueError,"core polynomial"):
            verify_weight(fixture(p=[[0,0,"1"],[3,0,"1"]]))

    def test_core_requires_exact_break(self):
        d=fixture(t=["0","1/2","1"])
        d["central_radius"]="1/3"
        with self.assertRaisesRegex(ValueError,"positive t break"):
            verify_weight(d)

    def test_origin_flat_not_merely_joined(self):
        d=fixture("eps",p=[[0,1,"1"]])
        with self.assertRaisesRegex(ValueError,"origin trace"):
            verify_weight(d)

    def test_exact_nonnegativity_by_subdivision(self):
        # (t-1/2)^2 >=0, but middle degree-2 Bernstein coefficient is -1/4.
        p=[[0,0,"1/4"],[1,0,"-1"],[2,0,"1"]]
        d=fixture("eps",p=p)
        with self.assertRaisesRegex(ValueError,"unresolved"):
            verify_weight(d)
        d["max_subdivision_depth"]=1
        r=verify_weight(d)
        self.assertEqual(r["certified_lower_bound"],"0")
        self.assertEqual(r["bernstein_boxes_checked"],6)

    def test_negative_interior_detected_after_split(self):
        p=[[0,0,"1/8"],[1,0,"-1"],[2,0,"1"]]
        with self.assertRaisesRegex(ValueError,"negative value"):
            verify_weight(fixture("eps",p=p,depth=1))

    def test_vorticity_nonneg_not_required(self):
        r=verify_weight(fixture("vorticity",p=[[0,0,"-1"]]))
        self.assertEqual(r["nonnegativity"],"not-required")
        self.assertIsNone(r["certified_lower_bound"])

    def test_reject_decay_and_order_mismatch(self):
        d=fixture("mu")
        d["decay"]=1
        with self.assertRaisesRegex(ValueError,"decay"):
            verify_weight(d)
        d=fixture("strain")
        d["chart"]["join_order"]=0
        with self.assertRaisesRegex(ValueError,"join order"):
            verify_weight(d)

    def test_nonneg_degree_cap(self):
        with self.assertRaisesRegex(ValueError,"degree budget"):
            verify_weight(fixture("eps",p=[[9,0,"1"]]))

    def test_zero_field(self):
        r=verify_weight(fixture("mu",p=[]))
        self.assertEqual(r["common_constant"],"0")
        self.assertEqual(r["certified_lower_bound"],"0")

    def test_origin_constant_must_be_common(self):
        d=fixture("eps")
        d["chart"]["upper"]["x_breaks"]=["0","1/2","1"]
        # Continuous in x at 1/2 but nonconstant at origin.
        d["chart"]["upper"]["pieces"]=[[[[0,0,"1"]],
                                       [[0,0,"1/2"],[0,1,"1"]]]]
        with self.assertRaisesRegex(ValueError,"origin trace"):
            verify_weight(d)


if __name__=="__main__":
    unittest.main()

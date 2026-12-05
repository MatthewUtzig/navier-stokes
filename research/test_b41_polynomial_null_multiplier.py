import unittest
from b41_polynomial_null_multiplier import SCHEMA, verify
from b41_polynomial_state_maps import verify as verify_chain
from test_b41_polynomial_state_maps import state, wrap, step
from test_b41_parametric_signed_tree import fixture, node


def example():
    t=[(1,1,0,0,"1")]
    return dict(schema=SCHEMA,old=state(2,0,t),initial_slaved=1,
                constraint_count=1,negative_form_terms=[],
                constraint_terms=[[0,0,0,0,"1"],[0,1,1,0,"-1"]],
                right_inverse_terms=[[0,0,0,0,"1"]],
                kernel_terms=[[0,0,1,0,"1"],[1,0,0,0,"1"]],
                kernel_left_terms=[[0,1,0,0,"1"]])


class TestNullMultiplier(unittest.TestCase):
    def test_saddle_congruence(self):
        r=verify(example())
        self.assertEqual(r["status"],"CONSTRUCTED")
        self.assertTrue(r["exact_saddle_congruence_verified"])
        self.assertEqual(r["restriction_terms"],[[0,0,0,0,"1"]])
        self.assertEqual(r["inertia_increment_vs_restriction"],[1,1,0])
        self.assertFalse(r["reachable_constraint_verified"])

    def test_chain_binds_actual_reachable_constraint(self):
        d=example(); m=verify(d)["step"]; t=m["form_terms"]
        s=step(d["old"],[(0,0,1,0,"1"),(1,0,0,0,"1")])
        tree=fixture(2,1,[node(None,front=t,leaf=t)])
        chain=wrap(state(1,0,[(0,0,0,0,"1")]),tree,[s,m],
                   q=[[0,0,0,0,"1"]])
        r=verify_chain(chain)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertTrue(r["finite_dimensional_model_nonnegative_verified"])
        self.assertFalse(r["full_certificate_verified"])
        s["state_map_terms"]=[[1,0,0,0,"1"]]
        r=verify_chain(chain)
        self.assertEqual(r["reason"],"state-step-not-certified")
        self.assertEqual(r["failed_step"],1)

    def test_negative_form_condition_is_separate(self):
        d=example()
        d["negative_form_terms"]=[[1,1,0,0,"1"]]
        m=verify(d)["step"]; t=m["form_terms"]
        s=step(d["old"],[(0,0,1,0,"1"),(1,0,0,0,"1")])
        chain=wrap(state(1,0,[(0,0,0,0,"1")]),
                   fixture(2,1,[node(None,front=t,leaf=t)]),[s,m],
                   q=[[0,0,0,0,"1"]])
        self.assertEqual(verify_chain(chain)["failed_step"],1)

    def test_old_free_coupling_and_negative_restriction(self):
        d=example()
        d["old"]=state(2,1,[(0,0,0,0,"-2"),(0,2,0,0,"3"),
                             (2,2,0,0,"-1")],[(1,0,0,0,"1")])
        d["negative_form_terms"]=[[1,1,0,0,"-1"]]
        r=verify(d)
        self.assertTrue(r["exact_saddle_congruence_verified"])
        self.assertIn([0,0,2,0,"-2"],r["restriction_terms"])
        self.assertIn([0,1,1,0,"3"],r["restriction_terms"])
        self.assertIn([1,0,0,0,"1"],r["step"]["L_terms"])

    def test_full_constraint_no_retained_block(self):
        d=dict(schema=SCHEMA,old=state(1,0,[(0,0,0,0,"-5")]),
               initial_slaved=1,constraint_count=1,negative_form_terms=[],
               constraint_terms=[[0,0,0,0,"1"]],right_inverse_terms=[[0,0,0,0,"1"]],
               kernel_terms=[],kernel_left_terms=[])
        r=verify(d)
        self.assertEqual(r["restriction_dimension"],0)
        self.assertEqual(r["restriction_terms"],[])
        self.assertEqual(r["inertia_increment_vs_restriction"],[1,1,0])

    def test_coordinate_mutations(self):
        for field,term in (("right_inverse_terms",0),("kernel_terms",0),
                           ("kernel_left_terms",0)):
            d=example(); d[field][term][-1]="2"
            with self.assertRaises(ValueError):
                verify(d)
        d=example(); d["constraint_count"]=True
        with self.assertRaises(ValueError):
            verify(d)

if __name__=="__main__":
    unittest.main()

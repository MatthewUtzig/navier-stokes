import copy
import unittest
from spline_polynomial_join_audit import SCHEMA as JOIN
from spline_weight_predicates_audit import POLICY,SCHEMA as WEIGHT
from weight_bundle_symmetry_audit import (
    SCHEMA,EPS_STEPS,MU_STEPS,verify_bundle,
)


def weight(kind,c="1",t=None):
    t=t or ["0","1"]
    order,d,shape,_=POLICY[kind]
    h={"t_breaks":t,"x_breaks":["0","1"],
       "pieces":[[[[0,0,c]]] for _ in t[1:]]}
    return {"schema":WEIGHT,"kind":kind,"decay":d,
            "central_radius":t[1] if shape=="core" else None,
            "max_subdivision_depth":0,
            "chart":{"schema":JOIN,"join_order":order,
                     "upper":copy.deepcopy(h),"lower":copy.deepcopy(h)}}


def step(u="2",l="3"):
    return {"decay":-1,"t_breaks":["0","1"],"x_breaks":["0","1"],
            "upper":[[u]],"lower":[[l]]}


def entry(kind,sign):
    w=weight(kind)
    w["chart"]["upper"]["pieces"][0][0].append([1,1,"1" if sign==1 else "2"])
    w["chart"]["lower"]["pieces"][0][0].append([1,1,"2" if sign==1 else "1"])
    names=EPS_STEPS if kind=="eps" else MU_STEPS
    out={"modes":[[1,2*sign]],"weight":w,
         **{k:step("2","3") if sign==1 else step("3","2") for k in names}}
    if kind=="mu":
        out["eta"]="1/5"
    return out


def fixture():
    return {"schema":SCHEMA,"chart":{"L0":"1","rc":"2","eps":"1/16","m":19},
            "central_radius":"1","c":"1/2","c_mu":"3/4",
            "classes":[{"strain":weight("strain"),"vorticity":weight("vorticity","-1")}],
            "class_table":[[0,0],[0,0]],"eps":[entry("eps",1),entry("eps",-1)],
            "mu":[entry("mu",1),entry("mu",-1)],"eps_mirror":[1,0],"mu_mirror":[1,0]}


class WeightBundle(unittest.TestCase):
    def test_complete_bundle(self):
        r=verify_bundle(fixture())
        self.assertEqual(r["positive_step_count"],20)
        self.assertEqual(r["residue_checks"],4)
        self.assertTrue(r["normalized_weight_values_verified"])
        self.assertTrue(r["normalized_flip_closed_values_verified"])
        self.assertFalse(r["full_certificate_verified"])
        self.assertFalse(r["upstream_mapping_verified"])

    def test_step_strict_positivity_and_coverage(self):
        for values in ([["0"]],[["-1"]],[],[["1","2"]]):
            d=fixture()
            d["eps"][0]["share1"]["upper"]=values
            with self.subTest(values=values),self.assertRaises(ValueError):
                verify_bundle(d)

    def test_chart_parameters(self):
        for key,v in (("L0","0"),("rc","-1"),("eps","1/8"),("m",True)):
            d=fixture()
            d["chart"][key]=v
            with self.subTest(key=key),self.assertRaises(ValueError):
                verify_bundle(d)

    def test_positive_mu_eta(self):
        d=fixture()
        d["mu"][0]["eta"]="0"
        with self.assertRaisesRegex(ValueError,"mu eta"):
            verify_bundle(d)

    def test_coercivity_constants(self):
        d=fixture()
        d["c_mu"]="1"
        with self.assertRaisesRegex(ValueError,"c_mu"):
            verify_bundle(d)

    def test_inconsistent_central_radius(self):
        d=fixture()
        d["classes"][0]["strain"]=weight("strain",t=["0","1/2","1"])
        with self.assertRaisesRegex(ValueError,"central radius"):
            verify_bundle(d)

    def test_class_neg_compares_weight_not_identifier(self):
        d=fixture()
        d["classes"].append(copy.deepcopy(d["classes"][0]))
        d["class_table"]=[[0,0,1]]
        verify_bundle(d)  # distinct indices, identical chart functions
        d["classes"][1]["strain"]=weight("strain","2")
        with self.assertRaisesRegex(ValueError,"class_neg"):
            verify_bundle(d)

    def test_class_flip_requires_reflection(self):
        d=fixture()
        d["central_radius"]="1/2"
        s=weight("strain",t=["0","1/2","1"])
        d["classes"][0]={"strain":s,"vorticity":weight("vorticity","-1",["0","1/2","1"])}
        s["chart"]["upper"]["pieces"][1][0]+=[
            [0,3,"-1/8"],[1,3,"3/4"],[2,3,"-3/2"],[3,3,"1"]]
        with self.assertRaisesRegex(ValueError,"class_flip"):
            verify_bundle(d)

    def test_nontrivial_residue_flip_pair(self):
        d=fixture()
        d["central_radius"]="1/2"
        c={"strain":weight("strain",t=["0","1/2","1"]),
           "vorticity":weight("vorticity","-1",["0","1/2","1"])}
        a=copy.deepcopy(c)
        a["strain"]["chart"]["upper"]["pieces"][1][0]+=[
            [0,3,"-1/8"],[1,3,"3/4"],[2,3,"-3/2"],[3,3,"1"]]
        b=copy.deepcopy(a)
        chart=b["strain"]["chart"]
        chart["upper"],chart["lower"]=chart["lower"],chart["upper"]
        d["classes"]=[c,a,b]
        d["class_table"]=[[0,0,0],[0,1,2],[0,2,1]]
        self.assertEqual(verify_bundle(d)["residue_checks"],9)

    def test_flip_checks_steps_not_only_modes(self):
        d=fixture()
        d["eps"][1]["scale"]["upper"][0][0]="7"
        with self.assertRaisesRegex(ValueError,"eps_flip"):
            verify_bundle(d)

    def test_flip_checks_modes(self):
        d=fixture()
        d["mu"][1]["modes"]=[[1,2]]
        with self.assertRaisesRegex(ValueError,"mu_flip"):
            verify_bundle(d)

    def test_perm_and_mode_duplicate_rejection(self):
        d=fixture()
        d["eps_mirror"]=[1,1]
        with self.assertRaisesRegex(ValueError,"permutation"):
            verify_bundle(d)
        d=fixture()
        d["eps"][0]["modes"].append([1,2])
        with self.assertRaisesRegex(ValueError,"duplicate mode"):
            verify_bundle(d)

    def test_out_of_range_class_index(self):
        d=fixture()
        d["class_table"][0][0]=2
        with self.assertRaisesRegex(ValueError,"class index"):
            verify_bundle(d)

    def test_empty_auxiliary_types_allowed(self):
        d=fixture()
        d["eps"]=d["mu"]=d["eps_mirror"]=d["mu_mirror"]=[]
        r=verify_bundle(d)
        self.assertEqual(r["positive_step_count"],0)

    def test_mirror_uses_values_not_proof_metadata(self):
        from spline_box_sos_audit import SCHEMA as SOS
        d=fixture()
        # Only one of the two mirror entries supplies an SOS proof.
        # 1+k*t*x = 1^2 + k*t*x*1^2 on [0,1]^2.
        def witness(k):
            return {"method":"sos","terms":[["1",0,[[0,0,"1"]]],
                                             [k,5,[[0,0,"1"]]]]}
        d["eps"][0]["weight"]={"schema":SOS,"weight":d["eps"][0]["weight"],
                              "upper_witnesses":[[witness("1")]],
                              "lower_witnesses":[[witness("2")]]}
        verify_bundle(d)
        d["eps"][0]["weight"]["lower_witnesses"][0][0]["terms"][1][0]="3"
        with self.assertRaisesRegex(ValueError,"SOS polynomial identity"):
            verify_bundle(d)

    def test_noninvolutive_permutation_of_duplicate_entries(self):
        d=fixture()
        e=entry("eps",1)
        e["weight"]=weight("eps")
        e["modes"]=[[1,0]]
        for k in EPS_STEPS:
            e[k]=step("2","2")
        d["eps"]=[copy.deepcopy(e) for _ in range(3)]
        d["eps_mirror"]=[1,2,0]
        self.assertEqual(verify_bundle(d)["eps_count"],3)

    def test_canonical_polynomial_order_and_zeros(self):
        d=fixture()
        q=d["eps"][1]["weight"]["chart"]["upper"]["pieces"][0][0]
        q.reverse()
        q.append([2,0,"0"])
        verify_bundle(d)


if __name__=="__main__":
    unittest.main()

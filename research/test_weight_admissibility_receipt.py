import copy
import unittest
from fractions import Fraction as F
from spline_polynomial_join_audit import SCHEMA as JOIN
from spline_weight_predicates_audit import POLICY,SCHEMA as WEIGHT
from weight_bundle_symmetry_audit import SCHEMA as BUNDLE,EPS_STEPS,MU_STEPS
from weight_admissibility_receipt import SCHEMA,sqrt_upper,mu_overlap,verify_receipt


def weight(kind,c="1"):
    order,d,shape,_=POLICY[kind]
    h={"t_breaks":["0","1"],"x_breaks":["0","1"],"pieces":[[[[0,0,c]]]]}
    return {"schema":WEIGHT,"kind":kind,"decay":d,
            "central_radius":"1" if shape=="core" else None,"max_subdivision_depth":0,
            "chart":{"schema":JOIN,"join_order":order,
                     "upper":copy.deepcopy(h),"lower":copy.deepcopy(h)}}


def entry(kind,sign,c="1"):
    step={"t_breaks":["0","1"],"x_breaks":["0","1"],
          "upper":[["1"]],"lower":[["1"]],"decay":0}
    names=EPS_STEPS if kind=="eps" else MU_STEPS
    e={"modes":[[1,2*sign]],"weight":weight(kind,c),
       **{k:copy.deepcopy(step) for k in names}}
    if kind=="mu":
        e["eta"]="1"
    return e


def fixture():
    b={"schema":BUNDLE,"chart":{"L0":"2","rc":"1","eps":"1/16","m":19},
       "central_radius":"1","c":"1/2","c_mu":"1/2",
       "classes":[{"strain":weight("strain"),"vorticity":weight("vorticity","-1")}],
       "class_table":[[0]],"eps":[entry("eps",1),entry("eps",-1)],
       "mu":[entry("mu",1),entry("mu",-1)],"eps_mirror":[1,0],"mu_mirror":[1,0]}
    return {"schema":SCHEMA,"bundle":b,"period":"6",
            "eps_frames":["1/4","-1/4"],"mu_frames":["1/4","-1/4"]}


class AdmissibilityReceipt(unittest.TestCase):
    def test_complete_receipt(self):
        r=verify_receipt(fixture())
        for k,v in {"eps_sup":"2","eps_grad_sup":"1","eps_decay_bound":"2",
                    "mu_decay_bound":"4","convD_decay_bound":"1","convZ_decay_bound":"1",
                    "mu_ratio":"2/3","mu_supported_labels":4}.items():
            self.assertEqual(r[k],v)
        self.assertEqual(r["eps_one_sided_frequency_lower"],["3/2","3/2"])
        self.assertFalse(r["full_IsAdmissibleWeak_verified"])
        self.assertFalse(r["full_certificate_verified"])

    def test_exact_sqrt_rounding(self):
        for v in (F(0),F(1,4),F(2,3),F(1,10**20),F(12345,7)):
            z=sqrt_upper(v)
            self.assertGreaterEqual(z*z,v)
            if z>0:
                self.assertLess((z-F(1,2**16))**2,v)
        self.assertEqual(sqrt_upper(F(1,4)),F(1,2))

    def test_frame_mirror_mismatch(self):
        d=fixture()
        d["eps_frames"]=["1/4","1/4"]
        with self.assertRaisesRegex(ValueError,"frame reflection"):
            verify_receipt(d)

    def test_reject_negative_or_zero_frame_frequency(self):
        d=fixture()
        for f in ("-1/2","-1"):
            d["mu_frames"]=[f,str(-F(f))]
            with self.subTest(f=f),self.assertRaisesRegex(ValueError,"strictly positive"):
                verify_receipt(d)

    def test_frame_count_and_period(self):
        d=fixture()
        d["period"]="0"
        with self.assertRaisesRegex(ValueError,"period"):
            verify_receipt(d)
        d=fixture()
        d["mu_frames"]=[]
        with self.assertRaisesRegex(ValueError,"frame count"):
            verify_receipt(d)

    def test_mu_overlap_support_and_sharp_sum(self):
        entries=[{"modes":[[1,0],[2,1]]},{"modes":[[1,0]]}]
        ratio,n=mu_overlap(entries,[F(0),F(0)],[F(2),F(3)],F(6))
        self.assertEqual(ratio,F(5))
        self.assertEqual(n,4)
        # Weighted Cauchy is exact for the common frequency 1.
        self.assertEqual((F(2)+F(3))**2,ratio*(F(2)+F(3)))

    def test_mu_overlap_uses_piece_frequency(self):
        entries=[{"modes":[[1,2]]},{"modes":[[1,2]]}]
        ratio,n=mu_overlap(entries,[F(1,2),F(1)],[F(2),F(3)],F(6))
        self.assertEqual(ratio,F(2))
        self.assertEqual(n,2)

    def test_empty_auxiliary_collections(self):
        d=fixture()
        for key in ("eps","mu","eps_mirror","mu_mirror"):
            d["bundle"][key]=[]
        d["eps_frames"]=d["mu_frames"]=[]
        r=verify_receipt(d)
        self.assertEqual(r["eps_sup"],"0")
        self.assertEqual(r["mu_ratio"],"0")

    def test_empty_mode_set_vacuous_one_sided(self):
        d=fixture()
        for e in d["bundle"]["mu"]:
            e["modes"]=[]
        r=verify_receipt(d)
        self.assertEqual(r["mu_ratio"],"0")
        self.assertEqual(r["mu_one_sided_frequency_lower"],["1","1"])

    def test_weighted_decay_mixed_core(self):
        d=fixture()
        d["bundle"]["central_radius"]="1/2"
        for kind in ("strain","vorticity"):
            w=d["bundle"]["classes"][0][kind]
            w["central_radius"]="1/2"
            for side in ("upper","lower"):
                c="1" if kind=="strain" else "-1"
                w["chart"][side]["t_breaks"]=["0","1/2","1"]
                w["chart"][side]["pieces"]=[[[[0,0,c]]],
                    [[[0,0,"7/8" if kind=="strain" else "-9/8"],
                      [1,0,"3/4"],[2,0,"-3/2"],[3,0,"1"]]]]
        r=verify_receipt(d)
        self.assertGreaterEqual(F(r["convD_decay_bound"]),F(1))
        self.assertGreaterEqual(F(r["convZ_decay_bound"]),F(1))

    def test_mu_ratio_covers_negative_label_without_double_count(self):
        r,n=mu_overlap([{"modes":[[-1,0]]}],[F(0)],[F(3)],F(6))
        self.assertEqual(r,F(3))
        self.assertEqual(n,2)


if __name__=="__main__":
    unittest.main()

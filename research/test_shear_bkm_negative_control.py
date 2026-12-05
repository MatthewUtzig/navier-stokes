"""End-to-end tests with an actual explicit regular unforced solution."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import unittest

from moana_ns_bkm_receipts import digest, scope_digest
from moana_ns_weighted_bkm_receipts import (
    bind_weighted_receipts, verify_bound, weighted_receipt_digest,
)
from frequency_bkm_receipt import frequency_bkm_lower
from multiband_spectral_debt import uniform_spectral_debt
from shear_bkm_negative_control import (
    exp_neg_bounds, shear_spectral_enclosures, total_shear_bkm_mass,
    weighted_shear_bkm_bounds,
)

NU="1/10"
MODES=[{"k":1,"amplitude":1},{"k":2,"amplitude":"1/2"}]


def test_scope():
    initial=digest({"domain":"T3-2pi","modes":MODES})
    return dict(schema_version="moana-ns-bkm-scope-v1",
                equation="ns3d-classical-unforced",domain="T3",
                domain_sha256=digest({"period":"2*pi","dimension":3}),
                initial_data_sha256=initial,
                trajectory_sha256=digest({"initial":initial,"viscosity":NU,
                                          "formula":"unforced-periodic-shear-v1"}),
                clock_sha256=digest({"time":"physical","origin":0}),
                time_coordinate="physical",viscosity=NU,origin=0,terminal=10)


def actual_receipt(name,kind,endpoints,weights):
    # This is a test-local analytic approval fixture, not remote authentication.
    lo,hi=weighted_shear_bkm_bounds(NU,MODES,endpoints,weights)
    cell_proofs=[]
    for j,w in enumerate(weights):
        e=endpoints[j:j+2]
        cell_proofs.append(digest({"endpoints":e,"weight":w,
                                  "bounds":weighted_shear_bkm_bounds(NU,MODES,e,[w])}))
    proof=digest({"formula":"explicit-shear","lower":lo,"upper":hi,
                  "cell_proof_sha256s":cell_proofs})
    verifier=sha256(Path(__file__).with_name("shear_bkm_negative_control.py").read_bytes()).hexdigest()
    return dict(schema_version="moana-ns-weighted-bkm-receipt-v1",
                scope_sha256=scope_digest(test_scope()),receipt_id=name,kind=kind,
                endpoints=endpoints,weights=weights,mass=lo if kind=="lower" else hi,
                task_manifest_sha256=digest({"name":name,"endpoints":endpoints,"weights":weights}),
                result_manifest_sha256=digest({"proof":proof,"kind":kind}),
                certificate_sha256=proof,verifier_sha256=verifier,
                mass_proof_sha256=proof,cell_proof_sha256s=cell_proofs)


class ShearControlTests(unittest.TestCase):
    def test_exponential_enclosures(self):
        self.assertEqual(exp_neg_bounds(0),("1","1"))
        lo,hi=map(Fraction,exp_neg_bounds(1))
        self.assertTrue(Fraction(36,100)<lo<=hi<Fraction(37,100))
        a,b=map(Fraction,exp_neg_bounds(2))
        self.assertTrue(a<=hi*hi and b>=lo*lo)
        tinylo,tinyhi=map(Fraction,exp_neg_bounds(10000))
        self.assertTrue(0<=tinylo<=tinyhi<=Fraction(1,2**79))

    def test_single_mode_exact_integral(self):
        lo,hi=map(Fraction,weighted_shear_bkm_bounds(1,[{"k":1,"amplitude":1}],[0,1],[1]))
        self.assertTrue(Fraction(63,100)<lo<=hi<Fraction(64,100))
        self.assertEqual(total_shear_bkm_mass(1,[{"k":1,"amplitude":1}]),"1")

    def test_total_finite_and_additivity(self):
        lo,hi=map(Fraction,weighted_shear_bkm_bounds(NU,MODES,[0,3],[1]))
        a,b=map(Fraction,weighted_shear_bkm_bounds(NU,MODES,[0,1],[1]))
        c,d=map(Fraction,weighted_shear_bkm_bounds(NU,MODES,[1,3],[1]))
        self.assertTrue(lo<=b+d and a+c<=hi)
        self.assertEqual(total_shear_bkm_mass(NU,MODES),"25/2")
        self.assertTrue(0<lo<=hi<Fraction(25,2))

    def test_actual_frequency_negative_control(self):
        enclosures=shear_spectral_enclosures(NU,MODES,0,1)
        q0lo,q0hi=map(Fraction,enclosures["q_start"])
        self.assertTrue(q0lo<=Fraction(8,5)<=q0hi)
        qlo,qhi=enclosures["q_uniform"]
        z=str((Fraction(qlo)+Fraction(qhi))/2)
        debt=uniform_spectral_debt(qlo,qhi,enclosures["bands"],z,1)
        self.assertEqual(frequency_bkm_lower(q0hi.__str__(),
                                            enclosures["q_end"][0],NU,debt),"0")

    def test_actual_weighted_receipt_chain(self):
        rows=[actual_receipt("a","lower",[0,2,3],[1,"1/4"]),
              actual_receipt("b","lower",[0,1,3],["1/4",1]),
              actual_receipt("c","upper",[1,2],[1])]
        approved=[weighted_receipt_digest(r) for r in rows]
        batch=bind_weighted_receipts(test_scope(),rows,approved)
        result=verify_bound(test_scope(),rows,approved,batch["batch_sha256"],
                            {k:"4/5" for k in batch["lower_keys"]},
                            {k:"3/5" for k in batch["upper_keys"]})
        certified=Fraction(result["bound"])
        lo,hi=map(Fraction,weighted_shear_bkm_bounds(NU,MODES,[0,3],[1]))
        self.assertTrue(lo-Fraction(1,2**36)<=certified<=hi)
        self.assertLess(certified,Fraction(25,2))
        altered=dict(rows[0],mass="100")
        with self.assertRaises(ValueError):
            bind_weighted_receipts(test_scope(),[altered]+rows[1:],approved)

    def test_zero_weight_and_invalid_inputs(self):
        self.assertEqual(weighted_shear_bkm_bounds(NU,MODES,[0,1],[0]),("0","0"))
        for modes in ([{"k":1,"amplitude":1}]*2,
                      [{"k":True,"amplitude":1}],
                      [{"k":1,"amplitude":0}]):
            with self.subTest(modes=modes),self.assertRaises(ValueError):
                weighted_shear_bkm_bounds(NU,modes,[0,1],[1])
        with self.assertRaises(ValueError):
            weighted_shear_bkm_bounds(NU,MODES,[0,0],[1])
        with self.assertRaises(ValueError):
            weighted_shear_bkm_bounds(NU,MODES,[0,1],[-1])


if __name__=="__main__":
    unittest.main()

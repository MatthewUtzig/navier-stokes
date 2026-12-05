"""Pack parser, negative tests, source parity, and fail-closed registration."""
import hashlib
import json
import sys
import unittest
from pathlib import Path
from verify import verify_bytes, MAX_BYTES

ROOT=Path(__file__).resolve().parent
RAW=(ROOT/"example.json").read_bytes()
REPO=ROOT.parents[3]


class ReceiptTests(unittest.TestCase):
    def changed(self,change):
        d=json.loads(RAW)
        change(d)
        return verify_bytes(json.dumps(d).encode())

    def test_example(self):
        r=verify_bytes(RAW)
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertEqual(r["bad_index_upper"],1)
        self.assertEqual(r["direct_bad_upper"],2)
        self.assertEqual(r["schur_bad_upper"],1)
        self.assertEqual(r["input_sha256"],hashlib.sha256(RAW).hexdigest())
        self.assertFalse(r["dispatch_authorized"])
        self.assertFalse(r["upstream_mapping_verified"])
        self.assertTrue(r["normalized_b41_bound_assumed"])

    def test_inconclusive(self):
        r=self.changed(lambda d:d.update(allowed_bad_index=0))
        self.assertEqual(r["status"],"inconclusive")
        self.assertFalse(r["dispatch_authorized"])

    def test_negative_inputs(self):
        for f in [
            lambda d:d.update(dispatch_authorized=True),
            lambda d:d.update(tau="1/1"),
            lambda d:d.update(tau="1e9"),
            lambda d:d.update(tau=1.0),
            lambda d:d.update(allowed_bad_index=True),
            lambda d:d.update(allowed_bad_index=2),
            lambda d:d.update(diagonal=["1"]*9),
            lambda d:d.update(box=[[["2","1"]], [["0","0"]]]),
            lambda d:d.update(box=[[["0","0"]]*5]*2),
        ]:
            with self.assertRaises(ValueError):
                self.changed(f)
        with self.assertRaisesRegex(ValueError,"duplicate"):
            verify_bytes(RAW.replace(b'"tau":',b'"tau":"1","tau":'))
        with self.assertRaises(ValueError):
            verify_bytes(b" "*(MAX_BYTES+1))

    def test_reference_source_parity(self):
        for name in ["b41_descartes_index.py","b41_interval_schur_inertia.py"]:
            self.assertEqual((ROOT/name).read_bytes(),(REPO/"research"/name).read_bytes())

    def test_registry_is_preflight_only(self):
        sys.path.insert(0,str(REPO/"moana-kernel"))
        from registry import validate_pack
        from runtime import MoanaKernelRuntime, AdmissionError
        r=validate_pack(ROOT)
        self.assertTrue(r["manifest_valid"],r)
        self.assertTrue(r["artifact_hashes_valid"],r)
        self.assertFalse(r["trusted"])
        self.assertFalse(r["execution_allowed"])
        runtime=MoanaKernelRuntime(trust_verifier=lambda *_:True)
        with self.assertRaises(AdmissionError):
            runtime.stage_pack("b41-unsigned",ROOT)


if __name__=="__main__":
    unittest.main(verbosity=2)

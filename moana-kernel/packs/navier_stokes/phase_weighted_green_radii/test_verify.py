import copy
import hashlib
import json
import unittest
from pathlib import Path
from verify import verify,load_bytes,MAX_BYTES

ROOT=Path(__file__).resolve().parent
EX=json.loads((ROOT/"example.json").read_text())
class TestGate(unittest.TestCase):
    def fixture(self): return copy.deepcopy(EX)
    def test_pass(self):
        r=verify(self.fixture())
        self.assertEqual(r["status"],"example-only-gate-satisfied")
        self.assertEqual(r["computed_squared_upper"],{"E":"1/100","beta":"1/16","gamma":"1/64"})
        for k in ("dispatch_authorized","input_bounds_independently_validated",
                  "source_hashes_rehashed","profile_existence_certified"):
            self.assertIs(r[k],False)
    def test_bad_ceiling(self):
        d=self.fixture(); d["ceilings"]["beta"]="1/5"
        self.assertEqual(verify(d)["status"],"example-only-gate-not-satisfied")
    def test_failed_invariance(self):
        d=self.fixture(); d["radius"]="1/20"
        self.assertEqual(verify(d)["status"],"example-only-gate-not-satisfied")
    def test_strict_contraction(self):
        d=self.fixture(); d["ceilings"]={"E":"1/10","beta":"1/2","gamma":"1/2"}
        d["radius"]="1/2"
        r=verify(d)
        self.assertEqual(r["strict_contraction_margin"],"0")
        self.assertEqual(r["status"],"example-only-gate-not-satisfied")
    def test_gap(self):
        d=self.fixture(); d["cells"][0]["start"]="1/10"
        with self.assertRaises(ValueError): verify(d)
    def test_incomplete_period(self):
        d=self.fixture(); d["cells"][0]["end"]="1/2"
        with self.assertRaises(ValueError): verify(d)
    def test_zero_delta(self):
        d=self.fixture(); d["delta_lower"]="0"
        with self.assertRaises(ValueError): verify(d)
    def test_noncanonical(self):
        d=self.fixture(); d["radius"]="2/10"
        with self.assertRaises(ValueError): verify(d)
    def test_bad_hash(self):
        d=self.fixture(); d["evidence"]["bounds_sha256"]="x"*64
        with self.assertRaises(ValueError): verify(d)
    def test_example_label(self):
        d=self.fixture(); d["example_only"]=False
        with self.assertRaises(ValueError): verify(d)
    def test_untrusted_fields(self):
        d=self.fixture(); d["dispatch_authorized"]=True
        with self.assertRaises(ValueError): verify(d)
    def test_duplicate_json(self):
        with self.assertRaises(ValueError): load_bytes(b'{"a":1,"a":2}')
    def test_input_limit(self):
        with self.assertRaises(ValueError): load_bytes(b" "* (MAX_BYTES+1))
    def test_manifest(self):
        m=json.loads((ROOT/"manifest.json").read_text())
        for a in m["artifacts"]:
            self.assertEqual(hashlib.sha256((ROOT/a["path"]).read_bytes()).hexdigest(),a["sha256"])
        self.assertFalse(m["runtime_execution"])
        for k in ("native_build","network","remote_dispatch"): self.assertFalse(m["resource_profile"][k])
if __name__=="__main__": unittest.main()

import importlib.util
from pathlib import Path
import sys
import unittest
ROOT=Path(__file__).resolve().parents[1]
PACK=ROOT/"packs"/"navier_stokes"/"exact_cell_reference"
sys.path[:0]=[str(ROOT),str(PACK),str(ROOT.parent/"research")]
from registry import validate_pack
from test_cell_tail_budget_link import fixture as budget
from test_cell_rational_mode_block import fixture as energy
spec=importlib.util.spec_from_file_location("exact_cell_reference",PACK/"verify.py")
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class Pack(unittest.TestCase):
    def test_hashes_and_denied_execution(self):
        r=validate_pack(PACK)
        self.assertTrue(r["manifest_valid"],r["errors"])
        self.assertTrue(r["artifact_hashes_valid"])
        self.assertFalse(r["execution_allowed"])
        self.assertFalse(r["dispatch_authorized"])

    def test_both_reference_lanes(self):
        for kind,fn in (("tail-budget",budget),("scaled-mode-energy",energy)):
            r=mod.verify(dict(schema=mod.SCHEMA,kind=kind,certificate=fn()))
            self.assertEqual(r["status"],"REFERENCE_CHECK_PASSED")
            self.assertFalse(r["full_certificate_verified"])
            self.assertFalse(r["dispatch_authorized"])

    def test_mutation(self):
        x=energy()
        x["claimed_value"]="1"
        r=mod.verify(dict(schema=mod.SCHEMA,kind="scaled-mode-energy",certificate=x))
        self.assertEqual(r["status"],"FAILED")

    def test_malformed(self):
        for raw in (b'{"x":1,"x":2}',b'{"x":NaN}',b'x'*65537):
            with self.assertRaises(ValueError):
                mod.decode(raw)
        with self.assertRaises(ValueError):
            mod.verify(dict(schema=mod.SCHEMA,kind="dispatch",certificate={}))

if __name__=="__main__":
    unittest.main()

"""Focused tests for the pinned offline B.41 exterior witness pack."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/"moana-kernel"))
from build_b41_exterior_witness_pack import PINS, assemble
from registry import validate_pack


class PackTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.pack = self.root/"pack"
        self.report = assemble(ROOT, self.pack)

    def run_input(self, data):
        raw = data if type(data) is bytes else json.dumps(data).encode()
        return subprocess.run([sys.executable,"-B",str(self.pack/"verify.py")],
                              input=raw,capture_output=True,timeout=5)

    def example(self):
        return json.loads((self.pack/"example.json").read_text())

    def test_deterministic_and_fail_closed(self):
        other = self.root/"other"
        self.assertEqual(self.report, assemble(ROOT, other))
        for file in self.pack.iterdir():
            self.assertEqual(file.read_bytes(), (other/file.name).read_bytes())
        self.assertTrue(self.report["manifest_valid"])
        self.assertTrue(self.report["artifact_hashes_valid"])
        for key in ("trusted","execution_allowed","dispatch_authorized"):
            self.assertFalse(self.report[key])
        with self.assertRaises(FileExistsError):
            assemble(ROOT,self.pack)

    def test_example_and_boundary(self):
        data = self.example()
        run = self.run_input(data)
        self.assertEqual(run.returncode,0,run.stderr)
        out = json.loads(run.stdout)
        self.assertEqual(out["status"],"example-only-positive-index-certified")
        self.assertEqual(out["criterion"],"leading-product")
        self.assertEqual((out["exterior_moment_upper"],out["leading_product_lower"]),("2500","10000"))
        self.assertFalse(out["upstream_certificate_verified"])
        data.update(lo=[["100","0"],["0","1"]],hi=[["100","0"],["0","1"]],tau="1",example_only=False)
        run = self.run_input(data)
        self.assertEqual(run.returncode,0,run.stderr)
        out = json.loads(run.stdout)
        self.assertEqual((out["status"],out["criterion"]),("inconclusive","none"))

    def test_aggregate_receipt(self):
        s = [1,1,-1,-1]
        y = [["2/3" if a==b else "1/3" for b in s] for a in s]
        # Select a coordinate witness so the leading-product test remains inconclusive.
        data = {"example_only":True,"d":["1"]*4,"lo":y,"hi":y,
                "witness":[["1"],["0"],["0"],["0"]],"b":1,"tau":"1"}
        run = self.run_input(data)
        self.assertEqual(run.returncode,0,run.stderr)
        out = json.loads(run.stdout)
        self.assertEqual(out["criterion"],"aggregate")
        self.assertEqual(out["aggregate_moment_lower"],"40/9")

    def test_malformed_and_untrusted_input(self):
        for field,value in (("b",True),("tau","2/2"),("tau","0"),("d",["0","1"]),
                            ("witness",[["0"],["0"]]),("dispatch_authorized",True)):
            data = self.example()
            data[field] = value
            self.assertNotEqual(self.run_input(data).returncode,0)
        self.assertNotEqual(self.run_input(b'{"b":1,"b":2}').returncode,0)
        self.assertNotEqual(self.run_input(b" "*32769).returncode,0)

    def test_source_and_artifact_tampering(self):
        source = self.root/"source"
        for rel in PINS:
            target = source/rel
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/rel,target)
        rel = next(iter(PINS))
        with (source/rel).open("ab") as f:
            f.write(b"\n# changed")
        with self.assertRaises(ValueError):
            assemble(source,self.root/"rejected")
        self.assertFalse((self.root/"rejected").exists())
        with (self.pack/"verify.py").open("ab") as f:
            f.write(b"\n# changed")
        self.assertFalse(validate_pack(self.pack)["artifact_hashes_valid"])

    def test_symlink_source_rejected(self):
        source = self.root/"symlink-source"
        for rel in PINS:
            target = source/rel
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/rel,target)
        rel = next(iter(PINS))
        (source/rel).unlink()
        (source/rel).symlink_to(ROOT/rel)
        with self.assertRaises((OSError,ValueError)):
            assemble(source,self.root/"rejected")
        self.assertFalse((self.root/"rejected").exists())


if __name__=="__main__":
    unittest.main()

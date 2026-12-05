"""Adversarial offline Moana pack tests; no runtime admission."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"moana-kernel"))
from build_b41_bernstein_replay_pack import PINS, assemble
from registry import validate_pack


class TestPack(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.pack=self.root/"pack"
        self.report=assemble(ROOT,self.pack)

    def example(self):
        return json.loads((self.pack/"example.json").read_text())

    def run_input(self,data):
        raw=data if type(data) is bytes else json.dumps(data).encode()
        return subprocess.run([sys.executable,"-B",str(self.pack/"verify.py")],
                              input=raw,capture_output=True,timeout=5)

    def test_determinism_and_fail_closed(self):
        other=self.root/"other"
        self.assertEqual(assemble(ROOT,other),self.report)
        for p in self.pack.iterdir():
            self.assertEqual(p.read_bytes(),(other/p.name).read_bytes())
        for k in ("manifest_valid","artifact_hashes_valid"):
            self.assertTrue(self.report[k])
        for k in ("trusted","execution_allowed","dispatch_authorized"):
            self.assertFalse(self.report[k])
        with self.assertRaises(FileExistsError):
            assemble(ROOT,self.pack)

    def test_example_and_false_inequality(self):
        d=self.example()
        run=self.run_input(d)
        self.assertEqual(run.returncode,0,run.stderr)
        out=json.loads(run.stdout)
        self.assertEqual(out["status"],"example-only-positive-index-certified")
        self.assertEqual(out["positive_index_lower_bound"],1)
        for k in ("input_bounds_independently_validated",
                  "upstream_certificate_verified","dispatch_authorized"):
            self.assertFalse(out[k])
        d["matrix"]["threshold"]="1"
        d["cover"]["input_sha256"]=hashlib.sha256(json.dumps(
            d["matrix"],sort_keys=True,separators=(",",":"),
            ensure_ascii=True,allow_nan=False).encode("ascii")).hexdigest()
        d["example_only"]=False
        run=self.run_input(d)
        self.assertEqual(run.returncode,0,run.stderr)
        self.assertEqual(json.loads(run.stdout)["status"],"inconclusive")

    def test_forged_or_malformed_receipts(self):
        for change in ("hash","paths","duplicate","bool","extra","oversize"):
            d=self.example()
            if change=="hash": d["cover"]["input_sha256"]="0"*64
            elif change=="paths": d["cover"]["leaf_paths"]=["0","1","2"]
            elif change=="duplicate": d=b'{"matrix":1,"matrix":2}'
            elif change=="bool": d["matrix"]["max_nonpositive"]=True
            elif change=="extra": d["dispatch_authorized"]=True
            elif change=="oversize": d=b" "*65537
            self.assertNotEqual(self.run_input(d).returncode,0,change)

    def test_tampered_source_and_artifact(self):
        source=self.root/"source"
        for rel in PINS:
            target=source/rel
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/rel,target)
        rel=next(iter(PINS))
        with (source/rel).open("ab") as stream:
            stream.write(b"\n# tampered")
        with self.assertRaises(ValueError):
            assemble(source,self.root/"rejected")
        self.assertFalse((self.root/"rejected").exists())
        with (self.pack/"b41_bernstein_index_replay.py").open("ab") as stream:
            stream.write(b"\n# tampered")
        self.assertFalse(validate_pack(self.pack)["artifact_hashes_valid"])

    def test_symlink_source(self):
        source=self.root/"source"
        for rel in PINS:
            target=source/rel
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/rel,target)
        rel=next(iter(PINS))
        (source/rel).unlink()
        (source/rel).symlink_to(ROOT/rel)
        with self.assertRaises((OSError,ValueError)):
            assemble(source,self.root/"rejected")
        self.assertFalse((self.root/"rejected").exists())


if __name__=="__main__":
    unittest.main()

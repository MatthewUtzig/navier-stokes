#!/usr/bin/env python3
"""Tests for byte-pinned assembly; no live scheduler or worker execution."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

KERNEL=Path(__file__).resolve().parents[1]
ROOT=KERNEL.parent
sys.path.insert(0,str(KERNEL))
import build_neumann_joint_support_pack as B
from registry import validate_pack


class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=KERNEL)
        self.addCleanup(self.tmp.cleanup)
        self.base=Path(self.tmp.name)

    def test_deterministic_and_fail_closed(self):
        a,b=self.base/"a",self.base/"b"
        for dest in (a,b):
            r=B.assemble(ROOT,dest)
            self.assertTrue(r["manifest_valid"])
            self.assertTrue(r["artifact_hashes_valid"])
            self.assertFalse(r["dispatch_authorized"])
        m=json.loads((a/"manifest.json").read_text())
        self.assertFalse(m["runtime_execution"])
        self.assertEqual(m["trust_state"],"unsigned-development")
        self.assertFalse(m["resource_profile"]["remote_dispatch"])
        self.assertFalse(m["resource_profile"]["network"])
        self.assertFalse(m["resource_profile"]["native_build"])
        self.assertEqual((a/"manifest.json").read_bytes(),(b/"manifest.json").read_bytes())
        for art in m["artifacts"]:
            rel=art["path"]
            data=(a/rel).read_bytes()
            self.assertEqual(data,(b/rel).read_bytes())
            self.assertEqual(hashlib.sha256(data).hexdigest(),art["sha256"])
        self.assertEqual(json.loads((a/"certificate.schema.json").read_text())
                         ["properties"]["dimension"]["maximum"],5)

    def test_tampered_source_refused_before_output(self):
        source=self.base/"source"
        source.mkdir()
        for rel in B.PINS:
            dest=source/rel
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/rel,dest)
        with (source/B.ENTRY).open("ab") as f:
            f.write(b"\n# tampered\n")
        out=self.base/"out"
        with self.assertRaises(ValueError):
            B.assemble(source,out)
        self.assertFalse(out.exists())

    def test_no_overwrite(self):
        out=self.base/"out"
        out.mkdir()
        (out/"witness").write_text("keep")
        with self.assertRaises(FileExistsError):
            B.assemble(ROOT,out)
        self.assertEqual((out/"witness").read_text(),"keep")

    def test_tampered_pack_refused(self):
        out=self.base/"out"
        B.assemble(ROOT,out)
        with (out/B.ENTRY).open("ab") as f:
            f.write(b"# changed")
        r=validate_pack(out)
        self.assertFalse(r["artifact_hashes_valid"])
        self.assertFalse(r["dispatch_authorized"])

    def test_symlink_source_refused(self):
        source=self.base/"source"
        source.mkdir()
        for rel in B.PINS:
            dest=source/rel
            dest.parent.mkdir(parents=True,exist_ok=True)
            if rel==B.ENTRY:
                dest.symlink_to(ROOT/rel)
            else:
                shutil.copyfile(ROOT/rel,dest)
        with self.assertRaises((OSError,ValueError)):
            B.assemble(source,self.base/"out")


if __name__=="__main__":
    unittest.main()

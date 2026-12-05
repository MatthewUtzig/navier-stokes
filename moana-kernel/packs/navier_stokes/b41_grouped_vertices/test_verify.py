#!/usr/bin/env python3
from pathlib import Path
import json
import hashlib
import unittest
from verify import verify_bytes, MAX_BYTES

RAW=Path(__file__).with_name("example.json").read_bytes()


class ReceiptTests(unittest.TestCase):
    def check(self,change):
        d=json.loads(RAW)
        change(d)
        return verify_bytes(json.dumps(d).encode())

    def test_example(self):
        r=verify_bytes(RAW)
        self.assertEqual(r["input_sha256"],hashlib.sha256(RAW).hexdigest())
        self.assertEqual(r["group_vertices"],16)
        self.assertEqual(r["eta"],"23/100")
        self.assertEqual(r["min_pivot_diagnostic"],"1/100")
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertFalse(r["dispatch_authorized"])
        self.assertFalse(r["upstream_mapping_verified"])
        self.assertTrue(r["normalized_b41_bound_assumed"])

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError,"duplicate"):
            verify_bytes(RAW.replace(b'"eta":',b'"eta":"0","eta":'))

    def test_extra_fields(self):
        with self.assertRaisesRegex(ValueError,"fields"):
            self.check(lambda d:d.update(dispatch_authorized=True))

    def test_dimension(self):
        with self.assertRaisesRegex(ValueError,"dimension"):
            self.check(lambda d:d.update(required_dimension=3))

    def test_bool(self):
        with self.assertRaises(ValueError):
            self.check(lambda d:d.update(max_total_vertices=True))

    def test_float(self):
        with self.assertRaises(ValueError):
            self.check(lambda d:d.update(eta=0.1))

    def test_big_rational(self):
        with self.assertRaises(ValueError):
            self.check(lambda d:d.update(eta="1"*25))

    def test_partition(self):
        with self.assertRaisesRegex(ValueError,"missing"):
            self.check(lambda d:d["groups"][0].update(indices=[0]))

    def test_margin(self):
        with self.assertRaisesRegex(ValueError,"nonpositive"):
            self.check(lambda d:d.update(eta="6/25"))

    def test_size(self):
        with self.assertRaisesRegex(ValueError,"oversized"):
            verify_bytes(b" "* (MAX_BYTES+1))


if __name__=="__main__":
    unittest.main(verbosity=2)

import unittest

from moana_ns_bkm_receipts import bind_receipts, receipt_digest, scope_digest
from check_dss_bkm_minimum_peak import solve_peak


def scope(**overrides):
    return {
        "schema_version": "moana-ns-bkm-scope-v1",
        "equation": "ns3d-classical-unforced", "domain": "R3",
        "domain_sha256": "a"*64, "initial_data_sha256": "b"*64,
        "trajectory_sha256": "c"*64, "clock_sha256": "d"*64,
        "time_coordinate": "physical", "viscosity": "1/100",
        "origin": "0", "terminal": "4", **overrides,
    }


def rec(sc, ident="w1", kind="lower", a=0, b=2, mass=2, **overrides):
    return {
        "schema_version": "moana-ns-bkm-receipt-v1",
        "scope_sha256": scope_digest(sc), "receipt_id": ident,
        "kind": kind, "start": a, "end": b, "mass": mass,
        "task_manifest_sha256": "1"*64, "result_manifest_sha256": "2"*64,
        "certificate_sha256": "3"*64, "verifier_sha256": "4"*64,
        **overrides,
    }


def verified(rows):
    # Fixture only: production approval must come from independent authority.
    return [receipt_digest(row) for row in rows]


class BindingTests(unittest.TestCase):
    def test_order_and_peak_integration(self):
        sc = scope()
        rows = [rec(sc), rec(sc, "w2", "lower", 1, 3, 2),
                rec(sc, "w3", "upper", 1, 2, 0)]
        result = bind_receipts(sc, rows, verified(rows))
        self.assertEqual(result, bind_receipts(sc, rows[::-1], verified(rows)))
        self.assertEqual(solve_peak(result["intervals"])["peak"], 2)

    def test_approval_is_external(self):
        sc = scope()
        row = rec(sc)
        with self.assertRaises(ValueError):
            bind_receipts(sc, [row], [])
        with self.assertRaises(ValueError):
            bind_receipts(sc, [{**row, "mass": 3}], verified([row]))

    def test_cross_scope(self):
        sc = scope()
        for other in [scope(trajectory_sha256="e"*64),
                      scope(initial_data_sha256="e"*64),
                      scope(clock_sha256="e"*64),
                      scope(domain_sha256="e"*64),
                      scope(viscosity="1/99"), scope(terminal=5)]:
            row = rec(other)
            with self.assertRaises(ValueError):
                bind_receipts(sc, [row], verified([row]))

    def test_scope_bounds(self):
        sc = scope(origin="1", terminal="4")
        for row in [rec(sc, a=0, b=2), rec(sc, a=1, b=4)]:
            with self.assertRaises(ValueError):
                bind_receipts(sc, [row], verified([row]))

    def test_duplicate(self):
        sc = scope()
        row = rec(sc)
        for rows in [[row, row], [row, rec(sc, mass=3)]]:
            with self.assertRaises(ValueError):
                bind_receipts(sc, rows, verified(rows))

    def test_normalized_digest(self):
        sc = scope()
        self.assertEqual(scope_digest(sc), scope_digest(scope(viscosity="2/200")))
        a, b = rec(sc, mass="2/1"), rec(sc, mass=2)
        self.assertEqual(receipt_digest(a), receipt_digest(b))
        self.assertEqual(bind_receipts(sc, [a], verified([b])),
                         bind_receipts(sc, [b], verified([a])))

    def test_invalid_rationals(self):
        sc = scope()
        for value in [True, 0.5, "1e1000000000", "0.5", "1/0", "1"*513,
                      1 << 900, "-1"]:
            with self.subTest(value=str(value)[:12]):
                with self.assertRaises(ValueError):
                    receipt_digest(rec(sc, mass=value))

    def test_invalid_scope(self):
        for bad in [scope(viscosity=0), scope(terminal=0),
                    scope(equation="forced"), scope(time_coordinate="similarity"),
                    scope(domain="R2"), scope(trajectory_sha256="x")]:
            with self.assertRaises(ValueError):
                scope_digest(bad)

    def test_malformed_approval_and_receipts(self):
        sc = scope()
        row = rec(sc)
        for approved in [None, receipt_digest(row), ["bad"]]:
            with self.assertRaises(ValueError):
                bind_receipts(sc, [row], approved)
        with self.assertRaises(ValueError):
            receipt_digest({**row, "proof_status": "independently-proved"})
        with self.assertRaises(ValueError):
            receipt_digest({**row, "kind": "estimate"})
        with self.assertRaises(ValueError):
            receipt_digest({**row, "receipt_id": "invalid/id"})

    def test_count_limit_and_empty(self):
        sc = scope()
        rows = [rec(sc), rec(sc, ident="w2")]
        with self.assertRaises(ValueError):
            bind_receipts(sc, rows, verified(rows), max_receipts=1)
        out = bind_receipts(sc, [], [])
        self.assertEqual(out["intervals"], {"lower": [], "upper": []})

    def test_batch_identity_changes(self):
        sc = scope()
        rows = [rec(sc), rec(sc, ident="w2")]
        a = bind_receipts(sc, rows, verified(rows))
        b = bind_receipts(sc, rows[:1], verified(rows))
        self.assertNotEqual(a["batch_sha256"], b["batch_sha256"])


if __name__ == "__main__":
    unittest.main()

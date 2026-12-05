import copy
import unittest

from moana_ns_bkm_receipts import scope_digest
from moana_ns_weighted_bkm_receipts import (
    bind_weighted_receipts, verify_bound, weighted_receipt_digest,
)


def scope():
    return dict(schema_version="moana-ns-bkm-scope-v1",
                equation="ns3d-classical-unforced", domain="R3",
                domain_sha256="a"*64, initial_data_sha256="b"*64,
                trajectory_sha256="c"*64, clock_sha256="d"*64,
                time_coordinate="physical", viscosity="1/100",
                origin=0, terminal=10)


def row(name, kind, endpoints, weights, mass):
    return dict(schema_version="moana-ns-weighted-bkm-receipt-v1",
                scope_sha256=scope_digest(scope()), receipt_id=name, kind=kind,
                endpoints=endpoints, weights=weights, mass=mass,
                task_manifest_sha256="1"*64, result_manifest_sha256="2"*64,
                certificate_sha256="3"*64, verifier_sha256="4"*64,
                mass_proof_sha256="5"*64, cell_proof_sha256s=["6"*64]*len(weights))


def approved(rows):
    # Synthetic test authority only. Production approval is external.
    return [weighted_receipt_digest(r) for r in rows]


class WeightedReceiptTests(unittest.TestCase):
    def setUp(self):
        self.rows = [row("first", "lower", [0, 2, 3], [1, "1/4"], 1),
                     row("second", "lower", [0, 1, 3], ["1/4", 1], 1),
                     row("cap", "upper", [1, 2], [1], 0)]
        self.approved = approved(self.rows)

    def test_common_refinement_and_optimal_dual(self):
        batch = bind_weighted_receipts(scope(), self.rows, self.approved)
        self.assertEqual(batch["endpoints"], ["0", "1", "2", "3"])
        self.assertEqual({tuple(r["weights"]) for r in batch["lower"]},
                         {("1", "1", "1/4"), ("1/4", "1", "1")})
        self.assertEqual(batch["upper"], [{"weights": ["0", "1", "0"], "mass": "0"}])
        result = verify_bound(scope(), list(reversed(self.rows)), self.approved,
                              batch["batch_sha256"],
                              {k: "4/5" for k in batch["lower_keys"]},
                              {k: "3/5" for k in batch["upper_keys"]},
                              kind="optimal", cell_masses=["4/5", 0, "4/5"])
        self.assertEqual(result["bound"], "8/5")

    def test_overlap_cannot_be_ignored(self):
        rows = self.rows[:2]
        batch = bind_weighted_receipts(scope(), rows, approved(rows))
        result = verify_bound(scope(), rows, approved(rows), batch["batch_sha256"],
                              {k: "1/2" for k in batch["lower_keys"]}, {},
                              kind="optimal", cell_masses=[0, 1, 0])
        self.assertEqual(result["bound"], "1")
        with self.assertRaises(ValueError):
            verify_bound(scope(), rows, approved(rows), batch["batch_sha256"],
                         {k: "4/5" for k in batch["lower_keys"]}, {})

    def test_no_extrapolation_through_gap(self):
        rows = [row("left", "lower", [0, 1], [2], 3),
                row("right", "lower", [4, 5], [1], 1)]
        batch = bind_weighted_receipts(scope(), rows, approved(rows))
        self.assertEqual(batch["endpoints"], ["0", "1", "4", "5"])
        self.assertEqual({tuple(r["weights"]) for r in batch["lower"]},
                         {("2", "0", "0"), ("0", "0", "1")})

    def test_canonical_identity(self):
        batch = bind_weighted_receipts(scope(), self.rows, self.approved)
        self.assertEqual(batch, bind_weighted_receipts(scope(), self.rows[::-1],
                                                      self.approved[::-1]))
        variant = copy.deepcopy(self.rows[0])
        variant["weights"][0] = "2/2"
        self.assertEqual(weighted_receipt_digest(variant), self.approved[0])

    def test_mutated_provenance_or_weight_rejected(self):
        for key, value in (("mass_proof_sha256", "9"*64),
                           ("cell_proof_sha256s", ["9"*64, "6"*64]),
                           ("weights", [1, "1/5"]), ("mass", 2),
                           ("verifier_sha256", "9"*64)):
            variant = copy.deepcopy(self.rows[0])
            variant[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                bind_weighted_receipts(scope(), [variant], self.approved)

    def test_mixed_scope_duplicate_and_terminal(self):
        other = scope()
        other["trajectory_sha256"] = "9"*64
        with self.assertRaises(ValueError):
            bind_weighted_receipts(other, self.rows, self.approved)
        with self.assertRaises(ValueError):
            bind_weighted_receipts(scope(), [self.rows[0]]*2, self.approved)
        variant = copy.deepcopy(self.rows[0])
        variant["mass"] = 2
        with self.assertRaises(ValueError):
            bind_weighted_receipts(scope(), [self.rows[0], variant],
                                  approved([self.rows[0], variant]))
        bad = row("late", "lower", [9, 10], [1], 1)
        with self.assertRaises(ValueError):
            bind_weighted_receipts(scope(), [bad], approved([bad]))

    def test_bad_batch_and_multiplier_identity(self):
        batch = bind_weighted_receipts(scope(), self.rows, self.approved)
        lam = {k: "4/5" for k in batch["lower_keys"]}
        mu = {k: "3/5" for k in batch["upper_keys"]}
        with self.assertRaises(ValueError):
            verify_bound(scope(), self.rows, self.approved, "0"*64, lam, mu)
        with self.assertRaises(ValueError):
            verify_bound(scope(), self.rows, self.approved, batch["batch_sha256"], {}, mu)
        with self.assertRaises(ValueError):
            verify_bound(scope(), self.rows, self.approved, batch["batch_sha256"], lam,
                         {**mu, "0"*64: 0})

    def test_malformed_inputs(self):
        for key, value in (("endpoints", [0, 0, 1]), ("weights", [1, True]),
                           ("weights", [1, 0.25]), ("weights", [1, "-1"]),
                           ("cell_proof_sha256s", ["6"*64]), ("mass", "-1"),
                           ("mass_proof_sha256", "not-a-hash")):
            variant = copy.deepcopy(self.rows[0])
            variant[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                weighted_receipt_digest(variant)
        with self.assertRaises(ValueError):
            bind_weighted_receipts(scope(), self.rows, [])
        with self.assertRaises(ValueError):
            bind_weighted_receipts(scope(), [], [])

    def test_common_grid_limit(self):
        # Individually legal; union has more than 65 endpoints.
        a = row("a", "lower", [f"{i}/100" for i in range(65)], [1]*64, 1)
        b = row("b", "lower", [f"{i}/100" for i in range(64, 129)], [1]*64, 1)
        with self.assertRaises(ValueError):
            bind_weighted_receipts(scope(), [a, b], approved([a, b]))


if __name__ == "__main__":
    unittest.main()

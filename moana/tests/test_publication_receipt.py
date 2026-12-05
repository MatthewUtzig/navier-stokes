"""Offline tests for the pure publication receipt gate."""
from copy import deepcopy
import unittest

from moana.fleet.publication_receipt import (
    CANDIDATE_SCHEMA, OBSERVATION_SCHEMA, observation_digest, validate_publication,
)

HEAD = "1" * 40
BASE = "2" * 40
MERGE = "3" * 40
MAIN = "4" * 40
NOW = 1_800_000_000
REPO = "MatthewUtzig/navier-stokes"
PATH = "research/result.md"


def fixture():
    candidate = {
        "schema": CANDIDATE_SCHEMA, "task_id": "NS-04",
        "repository": REPO, "base_ref": "main",
        "head_ref": "research/ns04-result", "pr_number": 12,
        "head_sha": HEAD, "files": {PATH: {"sha256": "a" * 64, "mode": "100644"}},
    }
    observation = deepcopy(candidate)
    observation.update(
        schema=OBSERVATION_SCHEMA, state="MERGED", merge_sha=MERGE, main_sha=MAIN,
        merge_parents=[BASE, HEAD], reachable_from_main=True,
        merged_at=NOW-10, observed_at=NOW-2, changed_paths=[PATH], deleted_paths=[],
    )
    return candidate, observation


class PublicationReceiptTest(unittest.TestCase):
    def check(self, candidate, observation, *, trust=True, **overrides):
        options = dict(expected_repository=REPO, expected_base_ref="main", now=NOW,
                       trusted_observation_digests=frozenset(
                           {observation_digest(observation)} if trust else set()))
        options.update(overrides)
        out = validate_publication(candidate, observation, **options)
        self.assertIs(out["dispatch_authorized"], False)
        self.assertEqual(out["scientific_verification"], "not_assessed")
        return out

    def reject(self, candidate, observation, **options):
        out = self.check(candidate, observation, **options)
        self.assertIs(out["publication_complete"], False)
        self.assertIsNone(out["receipt_digest"])
        self.assertTrue(out["reasons"])

    def test_confirmed_publication_is_not_dispatch(self):
        c, o = fixture()
        result = self.check(c, o)
        self.assertIs(result["publication_complete"], True)
        self.assertEqual(result["receipt_digest"], observation_digest(o))
        self.assertEqual(result["reasons"], [])

    def test_untrusted_digest(self):
        c, o = fixture()
        self.reject(c, o, trust=False)

    def test_trusted_snapshot_cannot_be_modified(self):
        c, o = fixture()
        digest = observation_digest(o)
        o["main_sha"] = "5" * 40
        self.reject(c, o, trusted_observation_digests=frozenset({digest}))

    def test_candidate_and_observation_binding(self):
        for field, replacement in [
            ("task_id", "NS-05"), ("head_ref", "research/other"),
            ("pr_number", 13), ("head_sha", "6" * 40),
            ("files", {PATH: {"sha256": "b" * 64, "mode": "100644"}}),
            ("files", {PATH: {"sha256": "a" * 64, "mode": "100755"}}),
        ]:
            with self.subTest(field=field, replacement=replacement):
                c, o = fixture()
                o[field] = replacement
                self.reject(c, o)

    def test_repository_and_base_are_pinned(self):
        for field, replacement in [("repository", "other/fork"), ("base_ref", "dev")]:
            with self.subTest(field=field):
                c, o = fixture()
                c[field] = o[field] = replacement
                self.reject(c, o)

    def test_incomplete_or_unreachable_merge(self):
        for field, replacement in [("state", "OPEN"), ("state", "QUEUED"),
                                   ("reachable_from_main", False), ("reachable_from_main", 1)]:
            with self.subTest(field=field, replacement=replacement):
                c, o = fixture()
                o[field] = replacement
                self.reject(c, o)

    def test_exact_merge_parent_policy(self):
        for field, replacement in [
            ("merge_parents", [BASE]), ("merge_parents", [HEAD, BASE]),
            ("merge_parents", [HEAD, HEAD]), ("merge_parents", [BASE, "5"*40]),
            ("merge_parents", [BASE, HEAD, MAIN]), ("merge_sha", HEAD),
            ("merge_sha", BASE), ("main_sha", HEAD),
        ]:
            with self.subTest(field=field, replacement=replacement):
                c, o = fixture()
                o[field] = replacement
                self.reject(c, o)

    def test_diff_paths_and_deletions(self):
        for field, replacement in [
            ("changed_paths", []), ("changed_paths", [PATH, PATH]),
            ("changed_paths", [PATH, "research/extra.md"]),
            ("changed_paths", ["/absolute"]), ("changed_paths", [PATH, "../escape"]),
            ("deleted_paths", [PATH]),
        ]:
            with self.subTest(field=field, replacement=replacement):
                c, o = fixture()
                o[field] = replacement
                self.reject(c, o)

    def test_file_mode_and_path_validation(self):
        for path, mode, digest in [
            ("../escape", "100644", "a"*64), ("/absolute", "100644", "a"*64),
            (".Git/config", "100644", "a"*64), (PATH, "120000", "a"*64),
            (PATH, "160000", "a"*64), (PATH, "100644", "A"*64),
            (PATH, "100644", "a"*63),
        ]:
            with self.subTest(path=path, mode=mode, digest=digest):
                c, o = fixture()
                c["files"] = o["files"] = {path: {"sha256": digest, "mode": mode}}
                o["changed_paths"] = [path]
                self.reject(c, o)

    def test_stale_future_invalid_time(self):
        for field, replacement in [
            ("observed_at", NOW-301), ("observed_at", NOW+1),
            ("observed_at", True), ("observed_at", "1800000000"),
            ("merged_at", NOW-1), ("merged_at", False),
        ]:
            with self.subTest(field=field, replacement=replacement):
                c, o = fixture()
                o[field] = replacement
                self.reject(c, o)

    def test_strict_config_and_schema(self):
        for overrides in [
            {"max_age": 301}, {"max_age": True}, {"now": False},
            {"trusted_observation_digests": set()}, {"expected_base_ref": "../main"},
        ]:
            with self.subTest(overrides=overrides):
                c, o = fixture()
                self.reject(c, o, **overrides)
        c, o = fixture()
        c["schema"] = "unknown"
        self.reject(c, o)
        c, o = fixture()
        o["dispatch_authorized"] = True
        self.reject(c, o)

    def test_ttl_boundary_and_order_invariance(self):
        c, o = fixture()
        o.update(merged_at=NOW-310, observed_at=NOW-300)
        reordered = dict(reversed(list(o.items())))
        self.assertEqual(observation_digest(o), observation_digest(reordered))
        self.assertTrue(self.check(c, reordered)["publication_complete"])
        self.reject(c, o, now=NOW+1)

    def test_main_may_equal_merge(self):
        c, o = fixture()
        o["main_sha"] = MERGE
        self.assertTrue(self.check(c, o)["publication_complete"])

    def test_malformed_shapes_fail_closed(self):
        c, o = fixture()
        for bad in (None, [], 0, True, {}, {"schema": CANDIDATE_SCHEMA}):
            with self.subTest(candidate=bad):
                self.reject(bad, o)
        for bad in (None, [], 0, True, {}):
            with self.subTest(observation=bad):
                self.reject(c, bad, trust=False)


if __name__ == "__main__":
    unittest.main()

"""Synthetic tests for the preflight-only adaptive cover shard protocol."""
import copy
import json
import unittest
from verify import plan, solve, aggregate, parse_request, dispatch_request


def example():
    return {"d": [[1,1],[1,1]],
            "y": [[[[-2,1],[2,1]],[[0,1],[0,1]]],
                  [[[1,1],[1,1]],[[1,4],[1,4]]]],
            "tau": [1,1], "b": 1, "shard_depth": 2}


class ShardProtocolTests(unittest.TestCase):
    def setUp(self):
        self.job = example()
        self.plan = plan(self.job)
        self.receipts = [solve(self.job, t["task_id"]) for t in self.plan["tasks"]]

    def test_complete_cover(self):
        self.assertEqual([t["prefix"] for t in self.plan["tasks"]],
                         ["00", "01", "10", "11"])
        result = aggregate(self.job, self.receipts[::-1])
        self.assertEqual(result["status"], "CERTIFIED")
        self.assertEqual(result["leaves"], ["00","010","011","100","101","11"])
        for obj in [self.plan, result]+self.receipts:
            self.assertIs(obj["dispatch_authorized"], False)

    def test_missing_or_duplicate_receipts(self):
        for bad in (self.receipts[:-1], self.receipts[:-1]+self.receipts[:1]):
            self.assertEqual(aggregate(self.job, bad)["status"], "INCONCLUSIVE")

    def test_forged_receipts(self):
        alterations = {"job_sha256": "0"*64, "task_id": "0"*64,
                       "prefix": "11", "leaves": ["11"],
                       "status": "INCONCLUSIVE", "dispatch_authorized": True}
        for field, value in alterations.items():
            bad = copy.deepcopy(self.receipts)
            bad[0][field] = value
            self.assertEqual(aggregate(self.job, bad)["status"], "INCONCLUSIVE")
        bad = copy.deepcopy(self.receipts)
        bad[1]["leaves"] = ["01"]  # full local box cannot pass the test
        self.assertEqual(aggregate(self.job, bad)["status"], "INCONCLUSIVE")
        bad = copy.deepcopy(self.receipts)
        bad[1]["leaves"] = ["010"]  # uncovered sibling
        self.assertEqual(aggregate(self.job, bad)["status"], "INCONCLUSIVE")

    def test_cross_job_replay_rejected(self):
        other = example()
        other["tau"] = [3,4]
        self.assertNotEqual(plan(other)["job_sha256"], self.plan["job_sha256"])
        self.assertEqual(aggregate(other,self.receipts)["status"], "INCONCLUSIVE")
        with self.assertRaises(ValueError):
            solve(other, self.plan["tasks"][0]["task_id"])

    def test_canonical_rationals(self):
        equivalent = example()
        equivalent["tau"] = [2,2]
        equivalent["y"][1][1] = [[2,8],[3,12]]
        self.assertEqual(plan(equivalent), self.plan)
        self.assertEqual(aggregate(equivalent, self.receipts)["status"], "CERTIFIED")

    def test_bounded_plan_and_degenerate_boxes(self):
        for depth in range(5):
            self.job["shard_depth"] = depth
            p = plan(self.job)
            self.assertLessEqual(len(p["tasks"]), 2**depth)
            self.assertEqual(p["internal_nodes"]+sum(t["node_budget"] for t in p["tasks"]), 511)
            self.assertTrue(all(t["cpu_threads"] == 1 for t in p["tasks"]))
        self.job["shard_depth"] = 5
        with self.assertRaises(ValueError):
            plan(self.job)
        degenerate = {"d":[[1,1]], "y":[[]], "tau":[1,1], "b":0, "shard_depth":4}
        p = plan(degenerate)
        self.assertEqual(len(p["tasks"]), 1)
        receipt = solve(degenerate,p["tasks"][0]["task_id"])
        self.assertEqual(aggregate(degenerate,[receipt])["status"], "CERTIFIED")

    def test_false_threshold_rejected(self):
        j = {"d":[[1,1]], "y":[[[[1,1],[1,1]]]], "tau":[1,1], "b":0, "shard_depth":4}
        p = plan(j)
        receipt = solve(j,p["tasks"][0]["task_id"])
        self.assertEqual(receipt["status"], "INCONCLUSIVE")
        receipt["status"] = "CERTIFIED"
        receipt["leaves"] = [""]
        self.assertEqual(aggregate(j,[receipt])["status"], "INCONCLUSIVE")

    def test_strict_json(self):
        for raw in (b'{"a":1,"a":2}',b'{"a":NaN}',b'{"a":1.0}',b' '*65537):
            with self.assertRaises(ValueError):
                parse_request(raw)
        req = parse_request(json.dumps({"op":"plan","job":self.job}).encode())
        self.assertEqual(dispatch_request(req),self.plan)
        req["unknown"] = 1
        with self.assertRaises(ValueError):
            dispatch_request(req)


if __name__ == "__main__":
    unittest.main()

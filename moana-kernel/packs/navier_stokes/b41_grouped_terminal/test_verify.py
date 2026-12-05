"""Synthetic Moana grouped terminal preflight regression."""
import copy
import json
import unittest
from fractions import Fraction as F
from verify import plan, solve, aggregate, dispatch_request, parse_request, pair


def make_job(d,y,groups,j,excluded=()):
    return {"d":[pair(v) for v in d],
            "y":[[[pair(lo),pair(hi)] for lo,hi in row] for row in y],
            "groups":[{"columns":cols,"tau":pair(tau),"bad":bad}
                      for cols,tau,bad in groups],
            "j":[[pair(v) for v in row] for row in j],
            "excluded":list(excluded)}


def star_job(excluded=(0,)):
    y = [[(F(59,100),F(61,100)) if i==0 else
          (F(9,100),F(11,100)) if i==k+1 else (0,0)
          for k in range(3)] for i in range(4)]
    return make_job([1]*4,y,[([k],F(2,5),0) for k in range(3)],
                    [[0]+[int(i==k) for k in range(3)] for i in range(3)],excluded)


def solve_all(job):
    return [solve(job,t["task_id"]) for t in plan(job)["tasks"]]


class PackTests(unittest.TestCase):
    def test_star_composition(self):
        job = star_job()
        p = plan(job)
        self.assertEqual(p["status"],"PREFLIGHT_ONLY")
        self.assertEqual([t["node_budget"] for t in p["tasks"]],[171,170,170])
        self.assertEqual(p["total_node_budget"],511)
        self.assertTrue(all(t["cpu_threads"]==1 for t in p["tasks"]))
        local = solve_all(job)
        self.assertTrue(all(r["status"]=="LOCAL_COVER_CERTIFIED" for r in local))
        result = aggregate(job,list(reversed(local)))
        self.assertEqual(result["status"],"CONDITIONAL_METRIC_CERTIFIED")
        self.assertEqual(result["metric"],[[[3,5] if i==k else [0,1]
                                           for k in range(3)] for i in range(3)])
        self.assertEqual(result["rank_bound"],1)
        for output in [p,result]+local:
            for key in ("dispatch_authorized","state_hypotheses_verified",
                        "pde_blowup_verified"):
                self.assertIs(output[key],False)

    def test_forgery_duplicate_missing_and_overbudget(self):
        job = star_job()
        recs = solve_all(job)
        for variant in (recs[:-1],[recs[0],recs[0],recs[2]]):
            self.assertEqual(aggregate(job,variant)["status"],"INCONCLUSIVE")
        for key,value in (("group_index",True),("dispatch_authorized",True),
                          ("state_hypotheses_verified",True),("pde_blowup_verified",True),
                          ("job_sha256","f"*64),("task_id","0"*64),("leaves",["0"]),
                          ("leaves",[""]*100),("leaves",["bad"]),
                          ("status","INCONCLUSIVE")):
            forged = copy.deepcopy(recs)
            forged[0][key] = value
            self.assertEqual(aggregate(job,forged)["status"],"INCONCLUSIVE",key)
        forged = copy.deepcopy(recs)
        forged[0]["metric"] = [[999]]
        self.assertEqual(aggregate(job,forged)["status"],"INCONCLUSIVE")

    def test_global_failure_despite_all_local_covers(self):
        job = star_job(excluded=())
        recs = solve_all(job)
        self.assertTrue(all(r["status"]=="LOCAL_COVER_CERTIFIED" for r in recs))
        self.assertEqual(aggregate(job,recs)["status"],"INCONCLUSIVE")
        other = star_job()
        self.assertEqual(aggregate(other,recs)["status"],"INCONCLUSIVE")

    def test_rank_only_zero_tasks(self):
        job = make_job([1,2],[[(2,2)],[(0,0)]],[([0],0,1)],[[0,1]],[0])
        self.assertEqual(plan(job)["tasks"],[])
        self.assertEqual(plan(job)["total_node_budget"],0)
        result = aggregate(job,[])
        self.assertEqual(result["status"],"CONDITIONAL_METRIC_CERTIFIED")
        self.assertEqual(result["metric"],[[[2,1]]])
        with self.assertRaises(ValueError):
            solve(job,"0"*64)

    def test_rotating_subspace_mixed_groups(self):
        y = [[(-2,2),(0,0),(0,0)],[(1,1),(F(1,4),F(1,4)),(0,0)],
             [(0,0),(0,0),(F(1,4),F(1,4))]]
        job = make_job([1]*3,y,[([0,1],F(99,100),1),([2],F(1,2),0)],
                       [[1,0,0],[0,0,1]])
        r = solve_all(job)
        self.assertGreater(len(r[0]["leaves"]),1)
        result = aggregate(job,r)
        self.assertEqual(result["status"],"CONDITIONAL_METRIC_CERTIFIED")
        self.assertEqual(result["metric"],[[[1,100],[0,1]],[[0,1],[1,2]]])
        r[0]["leaves"].pop()
        self.assertEqual(aggregate(job,r)["status"],"INCONCLUSIVE")

    def test_normalized_hash_and_strict_json(self):
        job = star_job()
        other = copy.deepcopy(job)
        other["d"][0] = [2,2]
        other["groups"][0]["tau"] = [4,10]
        self.assertEqual(plan(job),plan(other))
        request = {"op":"plan","job":job}
        self.assertEqual(dispatch_request(parse_request(json.dumps(request).encode())),plan(job))
        for raw in (b'{"op":"plan","op":"solve"}',b'{"x":0.5}',b'{"x":NaN}',
                    b' '*65537):
            with self.assertRaises(ValueError):
                parse_request(raw)

    def test_invalid_inputs(self):
        job = star_job()
        for change in ("duplicate","missing","bad_rank","bad_float","bad_excluded"):
            other = copy.deepcopy(job)
            if change=="duplicate":
                other["groups"][1]["columns"]=[0]
            elif change=="missing":
                other["groups"].pop()
            elif change=="bad_rank":
                other["groups"][0]["tau"]=[0,1]
            elif change=="bad_float":
                other["d"][0]=[1.0,1]
            else:
                other["excluded"]=[0,0]
            with self.assertRaises(ValueError,msg=change):
                plan(other)
        with self.assertRaises(ValueError):
            solve(job,"f"*64)


if __name__=="__main__":
    unittest.main()

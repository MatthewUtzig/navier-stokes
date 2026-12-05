"""Plan integrity, component cover, and independently replayed receipts."""
from fractions import Fraction as F
import copy
import unittest
from b41_sparse_shard_receipts import plan,run_shard,reduce_verified
from b41_sparse_weighted_inertia import certify_sparse_weighted


def col(entries,w=(1,1)):
    return {"weight":w,"entries":entries}


def job():
    cols=[]
    for i in range(8):
        cols.append(col([(2*i,2,2),(2*i+1,2,2)]))
        cols.append(col([(2*i,1,1),(2*i+1,1,1)]))
    cols.append(col([(16,8,8)],w=(0,0)))
    return [1]*18,cols,8,F(1,2)


class ShardTests(unittest.TestCase):
    def test_deterministic_cover(self):
        args=job()
        p=plan(*args)
        self.assertEqual(p,plan(*args))
        self.assertEqual(p["logical_slot_loads"],[16]*4)
        self.assertEqual(p["isolated_rows"],[16,17])
        self.assertEqual(len(p["tasks"]),8)
        self.assertEqual(sorted(i for t in p["tasks"] for i in t["body"]["rows"]),
                         list(range(16)))
        self.assertEqual(sorted(i for t in p["tasks"] for i in t["body"]["source_columns"]),
                         list(range(16)))
        self.assertFalse(p["dispatch_authorized"])

    def test_replayed_reduction(self):
        args=job()
        p=plan(*args)
        receipts=[run_shard(t) for t in reversed(p["tasks"])]
        r=reduce_verified(*args,receipts)
        direct=certify_sparse_weighted(*args)
        self.assertEqual(r["bad_index_upper"],direct["bad_index_upper"])
        self.assertEqual(r["positive_dimension_lower"],10)
        self.assertTrue(r["pass"])
        self.assertTrue(r["receipt_replay_verified"])
        self.assertFalse(r["dispatch_started"])

    def test_witness_improvement(self):
        cols=[col([(i,F(1,10),F(1,10)),((i+1)%10,F(1,10),F(1,10))])
              for i in range(10)]
        cols[0]["entries"][0]=(0,10,10)
        args=([1]*10,cols,1,F(1,2))
        t=plan(*args)["tasks"][0]
        a=reduce_verified(*args,[run_shard(t)])
        b=reduce_verified(*args,[run_shard(t,omit_rows=[0])])
        self.assertFalse(a["pass"])
        self.assertTrue(b["pass"])
        self.assertEqual(b["bad_index_upper"],1)

    def test_tampered_tasks_and_receipts(self):
        args=job()
        p=plan(*args)
        rs=[run_shard(t) for t in p["tasks"]]
        t=copy.deepcopy(p["tasks"][0])
        t["body"]["payload"]["tau"]="1"
        with self.assertRaisesRegex(ValueError,"digest mismatch"):
            run_shard(t)
        for bad in [rs[:-1],rs+[rs[0]],rs[:-1]+[rs[0]]]:
            with self.assertRaises(ValueError):
                reduce_verified(*args,bad)
        for field,value in [("bad_index_upper",0),("job_sha256","x"),
                            ("source_fingerprint","x"),("dispatch_authorized",True)]:
            bad=copy.deepcopy(rs)
            bad[0][field]=value
            with self.assertRaisesRegex(ValueError,"replay mismatch"):
                reduce_verified(*args,bad)
        with self.assertRaises(ValueError):
            reduce_verified(args[0],args[1],args[2],1,rs)

    def test_zero_tasks_and_malformed(self):
        args=([1,2],[col([(1,9,9)],w=(0,0))],0,1)
        p=plan(*args)
        self.assertEqual(p["tasks"],[])
        self.assertEqual(p["isolated_rows"],[0,1])
        self.assertTrue(reduce_verified(*args,[])["pass"])
        with self.assertRaises(ValueError):
            plan(*args,slots=5)
        with self.assertRaises(ValueError):
            plan([1],[col([(0,2,1)],w=(0,0))],0,1)

if __name__=="__main__":
    unittest.main()

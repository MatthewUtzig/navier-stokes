import unittest

from moana_reservation_gate import digest, validate_proposal


class ReservationTests(unittest.TestCase):
    def setUp(self):
        self.ids=["x24-01","x24-02","x24-03","x24-04"]
        self.limits={"max_parallel_jobs":2,"max_jobs_per_worker":1,
                     "max_cpu_slots_per_worker":2,"max_build_validation_jobs":1}
        self.snap={"schema":"moana-reservation-snapshot-v1",
                   "epoch":7,"revision":12,"issued_ms":1000,"expires_ms":16000,
                   "policy_sha256":"a"*64,"roster_sha256":"b"*64,
                   "hub_id":"x48-coordinator","dispatch_enabled":True,
                   "operator_approval":True,"limits":self.limits.copy(),
                   "workers":[{"worker_id":w,"admitted":True,"available_cpu_slots":2,
                               "observed_active_task_ids":[],
                               "admission_receipt_sha256":"c"*64} for w in self.ids],
                   "leases":[]}
        self.now=2000

    def task(self,tid="new",wid="x24-01",kind="research",slots=1):
        return {"task_id":tid,"worker_id":wid,"kind":kind,"cpu_slots":slots,
                "manifest_sha256":"d"*64}

    def lease(self,tid="old",wid="x24-02",kind="research",state="reserved"):
        return {**self.task(tid,wid,kind),"lease_id":"lease-"+tid,
                "state":state,"epoch":7}

    def proposal(self,*tasks):
        return {"schema":"moana-reservation-proposal-v1","epoch":self.snap["epoch"],
                "revision":self.snap["revision"],"snapshot_sha256":digest(self.snap),
                "assignments":list(tasks)}

    def check(self,p=None,**overrides):
        if p is None:
            p=self.proposal(self.task())
        catalog={t["task_id"]:{k:t[k] for k in ("kind","cpu_slots","manifest_sha256")}
                 for t in p["assignments"]}
        args={"verified_snapshot_sha256":digest(self.snap),
              "expected_policy_sha256":"a"*64,"expected_roster_sha256":"b"*64,
              "expected_hub_id":"x48-coordinator","expected_worker_ids":self.ids,
              "expected_limits":self.limits,"verified_tasks":catalog,"now_ms":self.now}
        args.update(overrides)
        return validate_proposal(self.snap,p,**args)

    def rejected(self,p=None,reason=None,**kwargs):
        r=self.check(p,**kwargs)
        self.assertFalse(r["proposal_valid"],r)
        self.assertFalse(r["dispatch_authorized"])
        self.assertIsNone(r["cas"])
        if reason is not None:
            self.assertEqual(r["reason"],reason)

    def test_valid_precondition_only(self):
        p=self.proposal(self.task(),self.task("next","x24-03"))
        r=self.check(p)
        self.assertTrue(r["proposal_valid"])
        self.assertFalse(r["dispatch_authorized"])
        self.assertEqual(r["cas"],{"epoch":7,"revision":12,"next_revision":13,
                                   "snapshot_sha256":digest(self.snap),
                                   "expires_ms":16000,"proposal_sha256":digest(p)})

    def test_pending_and_draining_count(self):
        self.snap["leases"]=[self.lease("one","x24-02"),self.lease("two","x24-03",state="draining")]
        self.rejected(reason="global_reservation_cap")

    def test_pending_worker_unavailable(self):
        self.snap["leases"]=[self.lease("one","x24-01")]
        self.rejected(reason="worker_reservation_cap")

    def test_serial_build_validation_cap(self):
        self.snap["leases"]=[self.lease(kind="build")]
        self.rejected(self.proposal(self.task(kind="validation")),
                      "serial_build_validation_cap")

    def test_running_reconciliation(self):
        self.snap["leases"]=[self.lease(state="running")]
        self.rejected(reason="telemetry_lease_disagreement")
        self.snap["workers"][1]["observed_active_task_ids"]=["old"]
        self.assertTrue(self.check()["proposal_valid"])

    def test_unledgered_running_and_reserved_mismatch(self):
        self.snap["workers"][1]["observed_active_task_ids"]=["old"]
        self.rejected(reason="telemetry_lease_disagreement")
        self.snap["leases"]=[self.lease()]
        self.rejected(reason="telemetry_lease_disagreement")

    def test_stale_epoch_and_snapshot(self):
        self.snap["leases"]=[self.lease()]
        self.snap["leases"][0]["epoch"]=6
        self.rejected(reason="stale_lease_epoch")
        self.snap["leases"]=[]
        p=self.proposal(self.task())
        self.snap["revision"]+=1
        self.rejected(p,"stale_proposal_snapshot")

    def test_race_requires_cas(self):
        p=self.proposal(self.task())
        q=self.proposal(self.task("other","x24-04"))
        a,b=self.check(p),self.check(q)
        self.assertTrue(a["proposal_valid"] and b["proposal_valid"])
        self.assertEqual(a["cas"]["revision"],b["cas"]["revision"])
        self.assertEqual(a["cas"]["snapshot_sha256"],b["cas"]["snapshot_sha256"])
        # Model the trusted coordinator successfully reserving exactly one
        # candidate and publishing a new authenticated revision.
        self.snap["leases"]=[self.lease("new","x24-01")]
        self.snap["revision"]=a["cas"]["next_revision"]
        self.rejected(q,"stale_proposal_snapshot")

    def test_expiry_and_unverified_digest(self):
        self.rejected(now_ms=16000,reason="snapshot_expired_future_or_overlong")
        self.rejected(now_ms=999,reason="snapshot_expired_future_or_overlong")
        self.rejected(verified_snapshot_sha256="f"*64,reason="snapshot_not_externally_verified")

    def test_revision_exhaustion(self):
        self.snap["revision"]=(1<<63)-2
        self.rejected(reason="revision_exhausted")

    def test_manifest_class_and_slot_binding(self):
        p=self.proposal(self.task(kind="research"))
        v={"new":{"kind":"build","cpu_slots":1,"manifest_sha256":"d"*64}}
        self.rejected(p,"task_manifest_binding_mismatch",verified_tasks=v)
        v["new"]["kind"]="research"
        v["new"]["cpu_slots"]=True
        self.rejected(p,"invalid_verified_cpu_request",verified_tasks=v)
        self.rejected(p,"task_manifest_unverified",verified_tasks={})

    def test_all_four_admission_and_hub(self):
        self.snap["workers"][3]["admitted"]=False
        self.rejected(reason="worker_not_admitted")
        self.snap["workers"][3]["admitted"]=True
        self.rejected(expected_hub_id="secondary-host",reason="hub_identity_mismatch")

    def test_policy_cannot_be_weakened(self):
        self.snap["limits"]["max_parallel_jobs"]=3
        self.rejected(reason="invalid_global_cap")
        self.snap["limits"]=self.limits.copy()
        self.snap["operator_approval"]=False
        self.rejected(reason="dispatch_not_approved")

    def test_duplicate_task_lease_and_worker(self):
        self.snap["leases"]=[self.lease(),self.lease("old","x24-03")]
        self.rejected(reason="duplicate_lease_id")
        self.snap["leases"]=[]
        self.rejected(self.proposal(self.task(),self.task("other")),
                      "worker_reservation_cap")

    def test_strict_integer_and_slots(self):
        self.snap["workers"][0]["available_cpu_slots"]=True
        self.rejected(reason="invalid_available_slots")
        self.snap["workers"][0]["available_cpu_slots"]=0
        self.rejected(reason="worker_cpu_slots_unavailable")


if __name__=="__main__":
    unittest.main()

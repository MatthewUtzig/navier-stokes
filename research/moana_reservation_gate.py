"""Pure epoch/revision-bound reservation proposal check for Moana.

This module never verifies signatures, grants leases, performs CAS, starts
workers, copies artifacts, changes policy, or authorizes dispatch.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
import re

MAX_I64 = (1 << 63) - 1
MAX_TTL_MS = 15_000
KINDS = {"research", "build", "validation"}
STATES = {"reserved", "running", "draining"}
LIMIT_KEYS = {"max_parallel_jobs", "max_jobs_per_worker",
              "max_cpu_slots_per_worker", "max_build_validation_jobs"}


class Hold(ValueError):
    pass


def require(condition, reason):
    if not condition:
        raise Hold(reason)


def fields(obj, keys, reason):
    require(type(obj) is dict and set(obj) == set(keys), reason)


def integer(value, lo, hi, reason):
    require(type(value) is int and lo <= value <= hi, reason)


def token(value, reason):
    require(type(value) is str and re.fullmatch(r"[A-Za-z0-9._:/-]{1,128}", value)
            is not None, reason)


def sha(value, reason):
    require(type(value) is str and re.fullmatch(r"[0-9a-f]{64}", value)
            is not None, reason)


def digest(obj):
    data = json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")
    return hashlib.sha256(data).hexdigest()


def validate_limits(limits):
    fields(limits,LIMIT_KEYS,"invalid_limits")
    integer(limits["max_parallel_jobs"],1,2,"invalid_global_cap")
    integer(limits["max_jobs_per_worker"],1,1,"invalid_worker_cap")
    integer(limits["max_cpu_slots_per_worker"],1,2,"invalid_cpu_cap")
    integer(limits["max_build_validation_jobs"],1,1,"invalid_serial_cap")


def task_fields(row, cap):
    token(row["task_id"],"invalid_task_id")
    token(row["worker_id"],"invalid_worker_id")
    require(type(row["kind"]) is str and row["kind"] in KINDS,"invalid_kind")
    integer(row["cpu_slots"],1,cap,"invalid_cpu_request")
    sha(row["manifest_sha256"],"invalid_manifest_digest")


def validate_proposal(snapshot, proposal, *, verified_snapshot_sha256,
                      expected_policy_sha256, expected_roster_sha256,
                      expected_hub_id, expected_worker_ids, expected_limits,
                      verified_tasks, now_ms):
    """Check a proposal against one externally authenticated snapshot.

    The verified digests, clock, expected identity/caps and task manifests
    must come from the trusted control plane, not the proposing chat.
    Success returns a CAS precondition only, never dispatch permission.
    The caller must atomically compare the epoch/revision/digest and
    recheck freshness before reserving; worker launch requires a separate
    signed fenced lease and all admission/network/resource gates.
    """
    try:
        fields(snapshot,{"schema","epoch","revision","issued_ms","expires_ms",
                         "policy_sha256","roster_sha256","hub_id",
                         "dispatch_enabled","operator_approval","limits",
                         "workers","leases"},"invalid_snapshot_schema")
        require(snapshot["schema"]=="moana-reservation-snapshot-v1","invalid_snapshot_version")
        require(snapshot["dispatch_enabled"] is True and
                snapshot["operator_approval"] is True,"dispatch_not_approved")
        for x in ("epoch","revision","issued_ms","expires_ms"):
            integer(snapshot[x],0,MAX_I64-1,"invalid_snapshot_counter:"+x)
        require(snapshot["revision"] < MAX_I64-1,"revision_exhausted")
        integer(now_ms,0,MAX_I64-1,"invalid_trusted_clock")
        require(snapshot["issued_ms"] <= now_ms < snapshot["expires_ms"] and
                0 < snapshot["expires_ms"]-snapshot["issued_ms"] <= MAX_TTL_MS,
                "snapshot_expired_future_or_overlong")
        for x,expected in (("policy_sha256",expected_policy_sha256),
                           ("roster_sha256",expected_roster_sha256)):
            sha(snapshot[x],"invalid_"+x)
            sha(expected,"invalid_expected_"+x)
            require(snapshot[x]==expected,"mismatched_"+x)
        token(snapshot["hub_id"],"invalid_hub_id")
        token(expected_hub_id,"invalid_expected_hub_id")
        require(snapshot["hub_id"]==expected_hub_id,"hub_identity_mismatch")
        validate_limits(snapshot["limits"])
        validate_limits(expected_limits)
        require(snapshot["limits"]==expected_limits,"policy_limits_mismatch")
        cap=expected_limits["max_cpu_slots_per_worker"]
        require(type(expected_worker_ids) in (tuple,list) and len(expected_worker_ids)==4,
                "expected_four_worker_ids")
        for wid in expected_worker_ids:
            token(wid,"invalid_expected_worker_id")
        require(len(set(expected_worker_ids))==4,"duplicate_expected_worker_id")
        require(expected_hub_id not in expected_worker_ids,"hub_in_worker_roster")
        require(type(snapshot["workers"]) is list and len(snapshot["workers"])==4,
                "incomplete_worker_roster")
        workers={}
        for row in snapshot["workers"]:
            fields(row,{"worker_id","admitted","available_cpu_slots",
                        "observed_active_task_ids","admission_receipt_sha256"},
                   "invalid_worker_record")
            wid=row["worker_id"]
            token(wid,"invalid_worker_id")
            require(wid not in workers,"duplicate_worker_id")
            require(row["admitted"] is True,"worker_not_admitted")
            sha(row["admission_receipt_sha256"],"invalid_admission_receipt")
            integer(row["available_cpu_slots"],0,cap,"invalid_available_slots")
            obs=row["observed_active_task_ids"]
            require(type(obs) is list and len(obs)<=1,"invalid_observed_task_count")
            for tid in obs:
                token(tid,"invalid_observed_task")
            workers[wid]=row
        require(set(workers)==set(expected_worker_ids),"worker_roster_mismatch")

        require(type(snapshot["leases"]) is list and len(snapshot["leases"])<=2,
                "invalid_lease_count")
        lease_ids=set()
        task_ids=set()
        occupied=Counter()
        running={wid:set() for wid in workers}
        draining={wid:set() for wid in workers}
        serial=0
        for lease in snapshot["leases"]:
            fields(lease,{"lease_id","task_id","worker_id","kind","cpu_slots",
                          "state","epoch","manifest_sha256"},"invalid_lease_record")
            task_fields(lease,cap)
            token(lease["lease_id"],"invalid_lease_id")
            integer(lease["epoch"],0,MAX_I64-1,"invalid_lease_epoch")
            require(lease["epoch"]==snapshot["epoch"],"stale_lease_epoch")
            require(type(lease["state"]) is str and lease["state"] in STATES,
                    "invalid_lease_state")
            wid,tid=lease["worker_id"],lease["task_id"]
            require(wid in workers,"unknown_lease_worker")
            require(lease["lease_id"] not in lease_ids,"duplicate_lease_id")
            require(tid not in task_ids,"duplicate_leased_task")
            lease_ids.add(lease["lease_id"])
            task_ids.add(tid)
            occupied[wid]+=1
            serial+=lease["kind"] in {"build","validation"}
            if lease["state"]=="running":
                running[wid].add(tid)
            if lease["state"]=="draining":
                draining[wid].add(tid)
        for wid,row in workers.items():
            observed=set(row["observed_active_task_ids"])
            require(running[wid] <= observed <= (running[wid]|draining[wid]),
                    "telemetry_lease_disagreement")
            require(occupied[wid]<=expected_limits["max_jobs_per_worker"],
                    "existing_worker_overcommit")
        require(len(task_ids)<=expected_limits["max_parallel_jobs"],
                "existing_global_overcommit")
        require(serial<=expected_limits["max_build_validation_jobs"],
                "existing_serial_overcommit")

        sha(verified_snapshot_sha256,"invalid_verified_snapshot_digest")
        actual=digest(snapshot)
        require(actual==verified_snapshot_sha256,"snapshot_not_externally_verified")
        fields(proposal,{"schema","epoch","revision","snapshot_sha256","assignments"},
               "invalid_proposal_schema")
        require(proposal["schema"]=="moana-reservation-proposal-v1","invalid_proposal_version")
        integer(proposal["epoch"],0,MAX_I64-1,"invalid_proposal_epoch")
        integer(proposal["revision"],0,MAX_I64-1,"invalid_proposal_revision")
        require(proposal["epoch"]==snapshot["epoch"] and
                proposal["revision"]==snapshot["revision"] and
                proposal["snapshot_sha256"]==actual,"stale_proposal_snapshot")
        assignments=proposal["assignments"]
        require(type(assignments) is list and 1<=len(assignments)<=2,
                "invalid_assignment_count")
        require(type(verified_tasks) is dict and len(verified_tasks)<=2,
                "invalid_verified_task_catalog")
        require(len(task_ids)+len(assignments)<=expected_limits["max_parallel_jobs"],
                "global_reservation_cap")
        for assignment in assignments:
            fields(assignment,{"task_id","worker_id","kind","cpu_slots",
                               "manifest_sha256"},"invalid_assignment")
            task_fields(assignment,cap)
            wid,tid=assignment["worker_id"],assignment["task_id"]
            require(wid in workers,"unknown_assignment_worker")
            require(tid not in task_ids,"duplicate_or_leased_task")
            require(occupied[wid]<expected_limits["max_jobs_per_worker"],
                    "worker_reservation_cap")
            require(assignment["cpu_slots"]<=workers[wid]["available_cpu_slots"],
                    "worker_cpu_slots_unavailable")
            verified=verified_tasks.get(tid)
            fields(verified,{"kind","cpu_slots","manifest_sha256"},"task_manifest_unverified")
            require(type(verified["kind"]) is str and verified["kind"] in KINDS,
                    "invalid_verified_task_kind")
            integer(verified["cpu_slots"],1,cap,"invalid_verified_cpu_request")
            sha(verified["manifest_sha256"],"invalid_verified_manifest_digest")
            require(all(verified[k]==assignment[k] for k in verified),
                    "task_manifest_binding_mismatch")
            task_ids.add(tid)
            occupied[wid]+=1
            serial+=assignment["kind"] in {"build","validation"}
            require(serial<=expected_limits["max_build_validation_jobs"],
                    "serial_build_validation_cap")
        return {"proposal_valid":True,"dispatch_authorized":False,
                "reason":"cas_precondition_only",
                "cas":{"epoch":snapshot["epoch"],"revision":snapshot["revision"],
                       "snapshot_sha256":actual,"expires_ms":snapshot["expires_ms"],
                       "next_revision":snapshot["revision"]+1,
                       "proposal_sha256":digest(proposal)}}
    except (Hold, ValueError, TypeError, KeyError, OverflowError) as exc:
        return {"proposal_valid":False,"dispatch_authorized":False,
                "reason":str(exc) if isinstance(exc,Hold) else "malformed_input",
                "cas":None}

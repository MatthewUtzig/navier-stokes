"""Deterministic support-component plans and replayed sparse index receipts.

Offline reference only. No network, scheduling, worker admission, or launch.
"""
from hashlib import sha256
import json
from pathlib import Path
from b41_descartes_index import rat
from b41_sparse_weighted_inertia import parse,components,certify_sparse_weighted
from check_real_signed_tree import require

PROTOCOL="moana.b41.sparse-support-shards.v1"
SOURCES=("b41_sparse_shard_receipts.py","b41_sparse_weighted_inertia.py",
         "b41_descartes_index.py","b41_interval_schur_inertia.py","check_real_signed_tree.py")


def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=True,
                      allow_nan=False).encode("ascii")


def digest(obj):
    return sha256(canonical(obj)).hexdigest()


def source_fingerprint():
    p=Path(__file__).resolve().parent
    return digest({f:sha256((p/f).read_bytes()).hexdigest() for f in SOURCES})


def normalized_job(diagonal,columns,b,tau,omit_rows,slots):
    require(type(b) is int and 0<=b<len(diagonal),"invalid bad dimension")
    require(type(slots) is int and 1<=slots<=4,"invalid logical slot count")
    d,active,tau,omit=parse(diagonal,columns,tau,omit_rows)
    job={"diagonal":[str(x) for x in d],"columns":[
            {"weight":[str(rat(x)) for x in c["weight"]],
             "entries":[[i,str(rat(a)),str(rat(z))]
                        for i,a,z in sorted(c["entries"])]}
            for c in columns],"bad_dimension":b,"tau":str(tau),
            "omit_rows":sorted(omit),"logical_slots":slots}
    return job,d,active,tau,omit


def plan(diagonal,columns,b,tau,omit_rows=(),slots=4):
    job,d,active,tau,omit=normalized_job(diagonal,columns,b,tau,omit_rows,slots)
    fp=source_fingerprint()
    jid=digest({"protocol":PROTOCOL,"source_fingerprint":fp,"job":job})
    tasks=[]
    isolated=[]
    loads=[0]*slots
    for rows,cols in sorted(components(len(d),active),key=lambda c:c[0][0]):
        if not cols:
            isolated.extend(rows)
            continue
        index={i:j for j,i in enumerate(rows)}
        payload={"diagonal":[str(d[i]) for i in rows],
                 "columns":[{"weight":[str(u),str(u)],
                             "entries":[[index[i],str(a),str(z)]
                                        for i,(a,z) in sorted(v.items())]}
                            for _,u,v in cols],
                 "tau":str(tau),"omit_rows":[index[i] for i in rows if i in omit]}
        body={"protocol":PROTOCOL,"job_sha256":jid,"source_fingerprint":fp,
              "rows":rows,"source_columns":[j for j,_,_ in cols],"payload":payload}
        cost=len(rows)+len(cols)+sum(len(v) for _,_,v in cols)
        slot=min(range(slots),key=lambda i:(loads[i],i))
        loads[slot]+=cost
        tasks.append({"task_id":digest(body),"logical_slot":slot,
                      "estimated_sparse_work":cost,"body":body})
    return {"protocol":PROTOCOL,"job_sha256":jid,"source_fingerprint":fp,
            "logical_slot_loads":loads,"isolated_rows":isolated,"tasks":tasks,
            "dispatch_authorized":False,"dispatch_started":False,
            "transport_performed":False}


def run_shard(task,omit_rows=None):
    require(type(task) is dict and set(task)==
            {"task_id","logical_slot","estimated_sparse_work","body"},"invalid shard task")
    body=task["body"]
    require(type(body) is dict and set(body)==
            {"protocol","job_sha256","source_fingerprint","rows","source_columns","payload"},
            "invalid shard body")
    require(body["protocol"]==PROTOCOL and body["source_fingerprint"]==source_fingerprint(),
            "shard protocol or verifier mismatch")
    require(task["task_id"]==digest(body),"shard content digest mismatch")
    p=body["payload"]
    require(type(p) is dict and set(p)=={"diagonal","columns","tau","omit_rows"},
            "invalid shard payload")
    omit=p["omit_rows"] if omit_rows is None else omit_rows
    r=certify_sparse_weighted(p["diagonal"],p["columns"],0,p["tau"],omit)
    return {"protocol":PROTOCOL,"job_sha256":body["job_sha256"],
            "task_id":task["task_id"],"source_fingerprint":body["source_fingerprint"],
            "omit_rows":sorted(omit),"bad_index_upper":r["bad_index_upper"],
            "positive_dimension_lower":r["positive_dimension_lower"],
            "dispatch_authorized":False}


def reduce_verified(diagonal,columns,b,tau,receipts,omit_rows=(),slots=4):
    """Reconstruct complete plan and independently replay every receipt."""
    p=plan(diagonal,columns,b,tau,omit_rows,slots)
    expected={t["task_id"]:t for t in p["tasks"]}
    require(type(receipts) is list and len(receipts)==len(expected),"incomplete receipt set")
    seen=set()
    total=0
    for r in receipts:
        require(type(r) is dict and type(r.get("task_id")) is str and
                r["task_id"] in expected and r["task_id"] not in seen,
                "foreign or duplicate receipt")
        require(type(r.get("omit_rows")) is list,"invalid omission witness")
        replay=run_shard(expected[r["task_id"]],r["omit_rows"])
        require(canonical(replay)==canonical(r),"receipt replay mismatch")
        total+=replay["bad_index_upper"]
        seen.add(r["task_id"])
    require(seen==set(expected),"missing receipt")
    return {"protocol":PROTOCOL,"job_sha256":p["job_sha256"],"pass":total<=b,
            "bad_index_upper":total,"positive_dimension_lower":len(diagonal)-total,
            "receipt_count":len(seen),"isolated_rows":p["isolated_rows"],
            "receipt_replay_verified":True,"actual_upstream_mapping_verified":False,
            "dispatch_authorized":False,"dispatch_started":False,
            "transport_performed":False}

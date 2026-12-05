"""Moana M1 preflight-only, byte-pinned B.41 lifted index cover shards.

No network, scheduling, execution authority or native code. X48 must replay
all leaves against the original job; worker claims are never proof evidence.
"""
import hashlib
import json
import sys
from fractions import Fraction as F
from pathlib import Path

from b41_adaptive_index_cover import normalize, split, MAX_NODES, MAX_DEPTH
from b41_lifted_index_bound import _leaf_method, verify_cover

VERSION = "moana.b41-lifted-cover-shards.v2"
ENGINE_SHA256 = "6d346e73ee6629f8b10a6eb624698a0cf901bbb53f0305296c1968bbcb139c05"
MAX_SHARD_DEPTH = 4
MAX_JSON_BYTES = 65536


def exact_keys(obj, keys):
    if type(obj) is not dict or set(obj) != set(keys):
        raise ValueError("unexpected object fields")


def q(pair):
    if (type(pair) is not list or len(pair) != 2 or
            any(type(v) is not int for v in pair) or pair[1] <= 0 or
            max(abs(pair[0]).bit_length(), pair[1].bit_length()) > 128):
        raise ValueError("bad rational pair")
    return F(*pair)


def pair(x):
    return [x.numerator, x.denominator]


def digest(obj):
    data = json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")
    return hashlib.sha256(data).hexdigest()


def normalize_job(job):
    exact_keys(job, ("d", "y", "tau", "b", "shard_depth"))
    d, y, tau, b = normalize(
        [q(x) for x in job["d"]],
        [[tuple(map(q, e)) for e in row] for row in job["y"]],
        q(job["tau"]), job["b"])
    depth = job["shard_depth"]
    if type(depth) is not int or not 0 <= depth <= MAX_SHARD_DEPTH:
        raise ValueError("bad shard depth")
    canonical = {"d": [pair(x) for x in d],
                 "y": [[[pair(a), pair(z)] for a, z in row] for row in y],
                 "tau": pair(tau), "b": b, "shard_depth": depth}
    return d, y, tau, b, depth, digest({"version": VERSION, "engine_sha256": ENGINE_SHA256, "job": canonical})


def _plan(job):
    d, y, tau, b, depth, job_hash = normalize_job(job)
    stack = [("", y)]
    shards = []
    internal = 0
    while stack:
        path, box = stack.pop()
        children = split(box) if len(path) < depth else None
        if children is None:
            shards.append((path, box))
        else:
            internal += 1
            stack.extend(((path+"1", children[1]), (path+"0", children[0])))
    share, remainder = divmod(MAX_NODES-internal, len(shards))
    tasks = []
    for i, (prefix, box) in enumerate(shards):
        fields = {"job_sha256": job_hash, "prefix": prefix,
                  "node_budget": share + int(i < remainder),
                  "cpu_threads": 1, "version": VERSION}
        task = dict(fields, task_id=digest(fields))
        tasks.append((task, box))
    return d, y, tau, b, job_hash, internal, tasks


def plan(job):
    *_, job_hash, internal, tasks = _plan(job)
    return {"status": "PREFLIGHT_ONLY", "version": VERSION,
            "job_sha256": job_hash, "internal_nodes": internal,
            "tasks": [task for task, _ in tasks], "dispatch_authorized": False}


def solve(job, task_id):
    d, _, tau, b, job_hash, _, tasks = _plan(job)
    match = [(task, box) for task, box in tasks if task["task_id"] == task_id]
    if len(match) != 1:
        raise ValueError("task ID not bound to job")
    task, box = match[0]
    stack = [(task["prefix"], box)]
    leaves = []
    nodes = 0
    status = "INCONCLUSIVE"
    try:
        while stack and nodes < task["node_budget"]:
            path, box = stack.pop()
            nodes += 1
            if _leaf_method(d, box, tau, b) is not None:
                leaves.append(path)
                continue
            children = split(box) if len(path) < MAX_DEPTH else None
            if children is None:
                break
            stack.extend(((path+"1", children[1]), (path+"0", children[0])))
        else:
            if not stack:
                status = "CERTIFIED"
    except ArithmeticError:
        pass
    return {"version": VERSION, "job_sha256": job_hash,
            "task_id": task_id, "prefix": task["prefix"], "status": status,
            "leaves": leaves if status == "CERTIFIED" else [],
            "dispatch_authorized": False}


def aggregate(job, receipts):
    """Recompute the exact plan and full proof, not claimed worker metrics."""
    d, y, tau, b, job_hash, _, tasks = _plan(job)
    expected = {task["task_id"]: task for task, _ in tasks}
    result = {"status": "INCONCLUSIVE", "version": VERSION,
              "job_sha256": job_hash, "dispatch_authorized": False}
    if type(receipts) is not list or len(receipts) != len(expected):
        return result
    seen = set()
    leaves = []
    for receipt in receipts:
        try:
            exact_keys(receipt, ("version", "job_sha256", "task_id", "prefix",
                                 "status", "leaves", "dispatch_authorized"))
        except ValueError:
            return result
        tid = receipt["task_id"]
        if type(tid) is not str or tid not in expected or tid in seen:
            return result
        task = expected[tid]
        if (receipt["version"] != VERSION or receipt["job_sha256"] != job_hash
                or receipt["prefix"] != task["prefix"]
                or receipt["status"] != "CERTIFIED"
                or receipt["dispatch_authorized"] is not False):
            return result
        paths = receipt["leaves"]
        if (type(paths) is not list or not paths or
                len(paths) > task["node_budget"] or
                len(leaves)+len(paths) > MAX_NODES or
                any(type(p) is not str or not p.startswith(task["prefix"])
                    or len(p) > MAX_DEPTH or set(p)-{"0","1"} for p in paths)):
            return result
        # Enforce the local node cap even if a worker fabricated its receipt.
        root = len(task["prefix"])
        all_nodes = {p[:i] for p in paths for i in range(root, len(p)+1)}
        if len(all_nodes) > task["node_budget"]:
            return result
        seen.add(tid)
        leaves.extend(paths)
    if seen == set(expected) and verify_cover(d, y, tau, b, leaves):
        result["status"] = "CERTIFIED"
        result["leaves"] = sorted(leaves)
    return result


def dispatch_request(request):
    if type(request) is not dict:
        raise ValueError("expected request object")
    op = request.get("op")
    if op == "plan":
        exact_keys(request, ("op", "job"))
        return plan(request["job"])
    if op == "solve":
        exact_keys(request, ("op", "job", "task_id"))
        return solve(request["job"], request["task_id"])
    if op == "aggregate":
        exact_keys(request, ("op", "job", "receipts"))
        return aggregate(request["job"], request["receipts"])
    raise ValueError("unknown operation")


def strict_object(items):
    out = {}
    for k, v in items:
        if k in out:
            raise ValueError("duplicate JSON field")
        out[k] = v
    return out


def reject_constant(value):
    raise ValueError("nonfinite JSON number")


def parse_request(raw):
    if len(raw) > MAX_JSON_BYTES:
        raise ValueError("request exceeds byte limit")
    return json.loads(raw, object_pairs_hook=strict_object,
                      parse_constant=reject_constant, parse_float=reject_constant)


def main():
    if len(sys.argv) != 2:
        raise ValueError("usage: verify.py request.json")
    with Path(sys.argv[1]).open("rb") as stream:
        raw = stream.read(MAX_JSON_BYTES+1)
    print(json.dumps(dispatch_request(parse_request(raw)), sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, TypeError, KeyError, ArithmeticError, OSError, RecursionError):
        print(json.dumps({"status": "REJECTED", "dispatch_authorized": False}))
        sys.exit(2)

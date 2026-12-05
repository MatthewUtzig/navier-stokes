"""Moana preflight-only grouped B.41 cover and terminal metric protocol."""
import hashlib
import json
import sys
from fractions import Fraction as F
from pathlib import Path

from b41_adaptive_index_cover import normalize, certify, MAX_NODES, MAX_DEPTH
from b41_grouped_terminal_metric import grouped_terminal_metric

VERSION = "moana.b41-grouped-terminal.v1"
MAX_JSON_BYTES = 65536


def exact_keys(obj, keys):
    if type(obj) is not dict or set(obj) != set(keys):
        raise ValueError("unexpected object fields")


def q(value):
    if (type(value) is not list or len(value) != 2 or
            any(type(v) is not int for v in value) or value[1] <= 0 or
            max(abs(value[0]).bit_length(),value[1].bit_length()) > 128):
        raise ValueError("invalid rational pair")
    return F(*value)


def pair(x):
    x = F(x)
    return [x.numerator,x.denominator]


def digest(obj):
    data = json.dumps(obj,sort_keys=True,separators=(",",":"),
                      ensure_ascii=True,allow_nan=False).encode("ascii")
    return hashlib.sha256(data).hexdigest()


def indices(values, size, nonempty=False):
    if (type(values) is not list or len(values)>size or
            (nonempty and not values) or
            any(type(i) is not int or not 0 <= i < size for i in values) or
            len(set(values)) != len(values)):
        raise ValueError("invalid indices")
    return tuple(values)


def _plan(job):
    exact_keys(job,("d","y","groups","j","excluded"))
    d,y,_,_ = normalize([q(x) for x in job["d"]],
                        [[tuple(map(q,e)) for e in row] for row in job["y"]],1,0)
    n,m = len(d),len(y[0])
    j = tuple(tuple(q(v) for v in row) for row in job["j"])
    if not 1 <= len(j) <= n or any(len(row)!=n for row in j):
        raise ValueError("invalid state map")
    excluded = tuple(sorted(indices(job["excluded"],n)))
    if type(job["groups"]) is not list or len(job["groups"])>m:
        raise ValueError("invalid groups")
    seen,groups,active = set(),[],[]
    for index,g in enumerate(job["groups"]):
        exact_keys(g,("columns","tau","bad"))
        cols = indices(g["columns"],m,nonempty=True)
        if seen.intersection(cols):
            raise ValueError("duplicate group column")
        seen.update(cols)
        rows = tuple(i for i in range(n)
                     if any(y[i][k] != (0,0) for k in cols))
        tau,bad = q(g["tau"]),g["bad"]
        if not 0<=tau<=1 or type(bad) is not int or not 0<=bad<=len(rows):
            raise ValueError("invalid local index threshold")
        if tau == 0:
            if bad < min(len(rows),len(cols)):
                raise ValueError("insufficient rank-only budget")
        else:
            if bad == len(rows):
                raise ValueError("no positive local dimension")
            active.append((index,rows,cols))
        groups.append({"columns":cols,"tau":tau,"bad":bad,"leaves":[]})
    if seen != set(range(m)):
        raise ValueError("incomplete column partition")
    canonical = {"d":[pair(x) for x in d],
                 "y":[[[pair(lo),pair(hi)] for lo,hi in row] for row in y],
                 "groups":[{"columns":list(g["columns"]),"tau":pair(g["tau"]),
                            "bad":g["bad"]} for g in groups],
                 "j":[[pair(x) for x in row] for row in j],
                 "excluded":list(excluded)}
    job_hash = digest({"version":VERSION,"job":canonical})
    tasks = []
    if active:
        share,remainder = divmod(MAX_NODES,len(active))
        for pos,(index,rows,cols) in enumerate(active):
            fields = {"version":VERSION,"job_sha256":job_hash,"group_index":index,
                      "rows":list(rows),"columns":list(cols),
                      "node_budget":share+int(pos<remainder),"cpu_threads":1}
            tasks.append(dict(fields,task_id=digest(fields)))
    return d,y,groups,j,excluded,job_hash,tasks


def _result(status,job_hash=None):
    result = {"status":status,"version":VERSION,"dispatch_authorized":False,
              "state_hypotheses_verified":False,"pde_blowup_verified":False}
    if job_hash is not None:
        result["job_sha256"] = job_hash
    return result


def plan(job):
    *_,job_hash,tasks = _plan(job)
    return dict(_result("PREFLIGHT_ONLY",job_hash),tasks=tasks,
                total_node_budget=sum(t["node_budget"] for t in tasks))


def solve(job,task_id):
    d,y,groups,_,_,job_hash,tasks = _plan(job)
    matches = [t for t in tasks if t["task_id"]==task_id]
    if len(matches)!=1:
        raise ValueError("unbound task ID")
    task = matches[0]
    rows,cols = task["rows"],task["columns"]
    group = groups[task["group_index"]]
    proof = certify([d[i] for i in rows],[[y[i][k] for k in cols] for i in rows],
                    group["tau"],group["bad"],max_nodes=task["node_budget"])
    status = "LOCAL_COVER_CERTIFIED" if proof["status"]=="CERTIFIED" else "INCONCLUSIVE"
    return dict(_result(status,job_hash),task_id=task_id,group_index=task["group_index"],
                leaves=list(proof["leaves"]))


def aggregate(job,receipts):
    d,y,groups,j,excluded,job_hash,tasks = _plan(job)
    result = _result("INCONCLUSIVE",job_hash)
    expected = {t["task_id"]:t for t in tasks}
    if type(receipts) is not list or len(receipts)!=len(expected):
        return result
    seen = set()
    for receipt in receipts:
        try:
            exact_keys(receipt,("status","version","dispatch_authorized",
                       "state_hypotheses_verified","pde_blowup_verified","job_sha256",
                       "task_id","group_index","leaves"))
        except ValueError:
            return result
        tid = receipt["task_id"]
        if type(tid) is not str or tid not in expected or tid in seen:
            return result
        task = expected[tid]
        if (receipt["status"]!="LOCAL_COVER_CERTIFIED" or receipt["version"]!=VERSION or
                receipt["job_sha256"]!=job_hash or type(receipt["group_index"]) is not int or
                receipt["group_index"]!=task["group_index"] or
                any(receipt[k] is not False for k in ("dispatch_authorized",
                      "state_hypotheses_verified","pde_blowup_verified"))):
            return result
        leaves = receipt["leaves"]
        if (type(leaves) is not list or not leaves or
                2*len(leaves)-1>task["node_budget"] or
                any(type(p) is not str or len(p)>MAX_DEPTH or set(p)-{"0","1"}
                    for p in leaves)):
            return result
        groups[task["group_index"]]["leaves"] = leaves[:]
        seen.add(tid)
    if seen!=set(expected):
        return result
    # No trust in worker-supplied supports, loads, ranks or metric entries.
    proof = grouped_terminal_metric(d,y,groups,j,excluded)
    if proof is None:
        return result
    return dict(_result("CONDITIONAL_METRIC_CERTIFIED",job_hash),
                metric=[[pair(v) for v in row] for row in proof["metric"]],
                loads=[pair(v) for v in proof["loads"]],
                row_metric=[[i,pair(v)] for i,v in proof["row_metric"]],
                rank_bound=proof["rank_bound"])


def dispatch_request(request):
    if type(request) is not dict:
        raise ValueError("expected request object")
    op = request.get("op")
    if op=="plan":
        exact_keys(request,("op","job"))
        return plan(request["job"])
    if op=="solve":
        exact_keys(request,("op","job","task_id"))
        return solve(request["job"],request["task_id"])
    if op=="aggregate":
        exact_keys(request,("op","job","receipts"))
        return aggregate(request["job"],request["receipts"])
    raise ValueError("unknown operation")


def strict_object(items):
    out = {}
    for k,v in items:
        if k in out:
            raise ValueError("duplicate JSON field")
        out[k] = v
    return out


def reject_number(value):
    raise ValueError("noninteger JSON number")


def parse_request(raw):
    if len(raw)>MAX_JSON_BYTES:
        raise ValueError("request exceeds byte limit")
    return json.loads(raw,object_pairs_hook=strict_object,
                      parse_constant=reject_number,parse_float=reject_number)


def main():
    if len(sys.argv)!=2:
        raise ValueError("usage: verify.py request.json")
    with Path(sys.argv[1]).open("rb") as stream:
        raw = stream.read(MAX_JSON_BYTES+1)
    print(json.dumps(dispatch_request(parse_request(raw)),sort_keys=True))


if __name__=="__main__":
    try:
        main()
    except (ValueError,TypeError,KeyError,ArithmeticError,OSError,RecursionError):
        print(json.dumps(_result("REJECTED"),sort_keys=True))
        sys.exit(2)

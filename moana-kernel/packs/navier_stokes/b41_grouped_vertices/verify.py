#!/usr/bin/env python3
"""Manual exact reference-only grouped B.41 receipt; no fleet actions."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from check_b41_grouped_vertex_majorants import certify_grouped

MAX_BYTES=131072
RATIONAL=re.compile(r"(?:0|-?[1-9][0-9]{0,23})(?:/[1-9][0-9]{0,23})?")
FIELDS={"schema_version","diagonal","basis","columns","groups","eta",
        "required_dimension","max_total_vertices"}


def unique(pairs):
    result={}
    for k,v in pairs:
        if k in result:
            raise ValueError("duplicate JSON key")
        result[k]=v
    return result


def bad_number(_):
    raise ValueError("floating point and nonfinite JSON values forbidden")


def rational(x):
    if not isinstance(x,str) or not RATIONAL.fullmatch(x):
        raise ValueError("bounded exact rational string required")
    return x


def array(x,lo,hi):
    if not isinstance(x,list) or not lo<=len(x)<=hi:
        raise ValueError("invalid array shape or size")
    return x


def vector(x):
    return [rational(v) for v in array(x,1,16)]


def matrix(x):
    return [vector(row) for row in array(x,1,16)]


def integer(x,lo,hi):
    if type(x) is not int or not lo<=x<=hi:
        raise ValueError("invalid bounded integer")
    return x


def verify_bytes(raw):
    if not isinstance(raw,bytes) or len(raw)>MAX_BYTES:
        raise ValueError("invalid or oversized input")
    doc=json.loads(raw.decode("utf-8"),object_pairs_hook=unique,
                   parse_float=bad_number,parse_constant=bad_number)
    if not isinstance(doc,dict) or set(doc)!=FIELDS:
        raise ValueError("invalid receipt fields")
    if doc["schema_version"]!="b41-grouped-vertex-v1":
        raise ValueError("unsupported schema")
    d=vector(doc["diagonal"])
    K=matrix(doc["basis"])
    C=[]
    for col in array(doc["columns"],0,32):
        C.append([[rational(v) for v in array(pair,2,2)]
                  for pair in array(col,1,16)])
    groups=[]
    for group in array(doc["groups"],0,32):
        if not isinstance(group,dict) or set(group)!={"indices","majorant"}:
            raise ValueError("invalid group fields")
        indices=[integer(j,0,31) for j in array(group["indices"],1,32)]
        groups.append((indices,matrix(group["majorant"])))
    needed=integer(doc["required_dimension"],1,16)
    budget=integer(doc["max_total_vertices"],1,256)
    eta=rational(doc["eta"])
    r=certify_grouped(d,K,C,groups,eta=eta,max_total_vertices=budget)
    if r["dimension"]<needed:
        raise ValueError("required dimension not certified")
    return {"status":"reference-only-verified","upstream_mapping_verified":False,
            "normalized_b41_bound_assumed":True,"dispatch_authorized":False,
            "dimension":r["dimension"],"required_dimension":needed,
            "groups":r["groups"],"group_vertices":r["group_vertices"],
            "eta":str(r["eta"]),"min_pivot_diagnostic":str(r["min_pivot_diagnostic"]),
            "input_sha256":hashlib.sha256(raw).hexdigest()}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("receipt",type=Path)
    args=p.parse_args()
    try:
        with args.receipt.open("rb") as f:
            raw=f.read(MAX_BYTES+1)
        r=verify_bytes(raw)
    except (OSError,ValueError,RecursionError,ZeroDivisionError) as exc:
        print("reference check rejected:",str(exc),file=sys.stderr)
        return 2
    print(json.dumps(r,sort_keys=True))
    return 0


if __name__=="__main__":
    raise SystemExit(main())

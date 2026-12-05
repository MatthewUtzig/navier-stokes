#!/usr/bin/env python3
"""Unsigned Moana reference: robust rational interval polynomial coercivity."""
from itertools import product
import hashlib
import json
import sys
from bernstein_cell_bound import rat, require, unique_keys
from bernstein_matrix_bound import SCHEMA as EXACT_SCHEMA, verify as exact_verify

SCHEMA = "navier_stokes.interval_bernstein_coercivity.v1"
MAX_BYTES = 65536


def parse(data):
    require(type(data) is dict and set(data) ==
            {"schema","dimension","terms","threshold","max_depth","max_cells"},
            "unexpected or missing fields")
    require(data["schema"] == SCHEMA,"unknown schema")
    n,d,c = data["dimension"],data["max_depth"],data["max_cells"]
    require(type(n) is int and 1 <= n <= 4,"invalid dimension")
    require(type(d) is int and 0 <= d <= 5,"invalid depth")
    require(type(c) is int and 1 <= c <= 128,"invalid total cell budget")
    require(type(data["threshold"]) is str and len(data["threshold"]) <= 48,
            "invalid threshold")
    rat(data["threshold"])
    require(type(data["terms"]) is list and len(data["terms"]) <= 128,
            "invalid term count")
    seen = set()
    for term in data["terms"]:
        require(type(term) is list and len(term) == 6,"invalid interval term")
        i,j,p,q,lo,hi = term
        require(all(type(k) is int for k in (i,j,p,q)) and
                0 <= i <= j < n and 0 <= p <= 4 and 0 <= q <= 4,
                "invalid index or exponent")
        key = (i,j,p,q)
        require(key not in seen,"duplicate coefficient interval")
        seen.add(key)
        require(type(lo) is str and type(hi) is str and
                len(lo)<=48 and len(hi)<=48,"endpoint cap exceeded")
        require(rat(lo) <= rat(hi),"reversed interval")
    return n,d,c


def verify(data):
    n,depth,cap = parse(data)
    # A global sign reversal gives exactly the same endpoint matrix.
    patterns = [(1,)+tail for tail in product((1,-1), repeat=n-1)]
    digest = hashlib.sha256(json.dumps(data, sort_keys=True,
        separators=(",",":"), allow_nan=False).encode("utf-8")).hexdigest()
    base = {"schema":SCHEMA,"canonical_input_sha256":digest,
            "interval_provenance_verified":False,
            "upstream_mapping_verified":False,"full_certificate_verified":False,
            "total_sign_patterns":len(patterns)}
    visited,checked,certified = 0,0,0
    for signs in patterns:
        if visited == cap:
            break
        terms = [[i,j,p,q,lo if signs[i]==signs[j] else hi]
                 for i,j,p,q,lo,hi in data["terms"]]
        r = exact_verify(dict(schema=EXACT_SCHEMA,dimension=n,terms=terms,
            threshold=data["threshold"],max_depth=depth,max_cells=cap-visited))
        checked += 1
        visited += r["visited"]
        if r["status"] == "CERTIFIED":
            certified += 1
        elif r["status"] == "COUNTEREXAMPLE":
            return dict(base,status="BOX_COUNTEREXAMPLE",visited=visited,
                        checked_sign_patterns=checked,certified_sign_patterns=certified,
                        sign_pattern=list(signs),point=r["point"],vector=r["vector"],
                        shifted_quadratic=r["shifted_quadratic"])
    status = "CERTIFIED" if certified == len(patterns) else "INCONCLUSIVE"
    result = dict(base,status=status,visited=visited,
                  checked_sign_patterns=checked,certified_sign_patterns=certified)
    if status == "CERTIFIED":
        result["lower_bound"] = data["threshold"]
    return result


def reject_constant(token):
    raise ValueError("non-standard JSON number")


def load(path):
    with open(path,"rb") as f:
        raw = f.read(MAX_BYTES+1)
    require(len(raw)<=MAX_BYTES,"input byte cap exceeded")
    return json.loads(raw.decode("utf-8"),object_pairs_hook=unique_keys,
                      parse_constant=reject_constant)


def main():
    try:
        require(len(sys.argv)==2,"usage: verify.py certificate.json")
        r = verify(load(sys.argv[1]))
        print(json.dumps(r,sort_keys=True))
        return 0 if r["status"]=="CERTIFIED" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError) as e:
        print(json.dumps({"schema":SCHEMA,"status":"REJECTED","reason":str(e),
            "interval_provenance_verified":False,"upstream_mapping_verified":False,
            "full_certificate_verified":False},sort_keys=True))
        return 2


if __name__ == "__main__":
    sys.exit(main())

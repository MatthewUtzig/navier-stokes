#!/usr/bin/env python3
"""Bounded exact symbolic gauge-identity reference; no upstream mapping."""
from fractions import Fraction as F
import hashlib
import json
import re
import sys

SCHEMA = "navier_stokes.b41_gauge_identity.v1"
MAX_BYTES = 65536
RATIONAL = re.compile(r"-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rat(x):
    require(type(x) is str and len(x) <= 48 and RATIONAL.fullmatch(x),
            "canonical bounded rational required")
    v = F(x)
    require(str(v) == x, "noncanonical rational")
    return v


def integer(x, lo, hi):
    return type(x) is int and lo <= x <= hi


def parse(data):
    require(type(data) is dict and set(data) == {
        "schema", "dimension", "slaved_dimension", "column_count",
        "parameter_count", "gauge_indices", "front_gain_terms", "column_terms"
    }, "unexpected or missing fields")
    require(data["schema"] == SCHEMA, "unknown schema")
    n, a, m, p = (data[k] for k in ("dimension", "slaved_dimension",
                                    "column_count", "parameter_count"))
    require(integer(n,1,12) and integer(a,1,n) and integer(m,0,16)
            and integer(p,0,4), "dimension cap exceeded")
    E = data["gauge_indices"]
    require(type(E) is list and 1 <= len(E) <= a
            and all(integer(i,0,a-1) for i in E)
            and len(set(E)) == len(E), "bad gauge indices")
    G, Y = {}, {}
    rows = data["front_gain_terms"]
    require(type(rows) is list and len(rows) <= 1024, "front term cap exceeded")
    for row in rows:
        require(type(row) is list and len(row) == 5, "bad front term")
        i,j,s,t,c = row
        require(integer(i,0,n-1) and integer(j,i,n-1)
                and integer(s,-1,p-1) and integer(t,s,p-1),
                "invalid front index or monomial")
        key = (i,j,s,t)
        require(key not in G, "duplicate front coefficient")
        G[key] = rat(c)
    rows = data["column_terms"]
    require(type(rows) is list and len(rows) <= 960, "column term cap exceeded")
    for row in rows:
        require(type(row) is list and len(row) == 4, "bad column term")
        i,j,s,c = row
        require(integer(i,0,n-1) and integer(j,0,m-1)
                and integer(s,-1,p-1), "invalid column index")
        key = (i,j,s)
        require(key not in Y, "duplicate column coefficient")
        Y[key] = rat(c)
    return n,m,p,sorted(E),G,Y


def verify(data):
    n,m,p,E,G,Y = parse(data)
    digest = hashlib.sha256(json.dumps(data,sort_keys=True,separators=(",",":"),
        allow_nan=False).encode("utf-8")).hexdigest()
    base = {"schema":SCHEMA,"canonical_input_sha256":digest,
            "identity_only":True,"parameterization_provenance_verified":False,
            "upstream_mapping_verified":False,"full_certificate_verified":False}
    pairs = sorted({(min(i,j),max(i,j)) for i in E for j in range(n)})
    checked = 0
    for i,j in pairs:
        for s in range(-1,p):
            for t in range(s,p):
                loss = sum((Y.get((i,h,s),F(0))*Y.get((j,h,t),F(0))
                    + (Y.get((i,h,t),F(0))*Y.get((j,h,s),F(0)) if s!=t else F(0))
                    for h in range(m)), F(0))
                value = G.get((i,j,s,t),F(0)) - loss
                checked += 1
                if value:
                    return dict(base,status="NONZERO_COEFFICIENT",
                        checked_coefficients=checked,
                        witness=[i,j,s,t,str(value)])
    return dict(base,status="CERTIFIED_IDENTITY",checked_coefficients=checked)


def unique_keys(pairs):
    out = {}
    for k,v in pairs:
        require(k not in out, "duplicate JSON key")
        out[k] = v
    return out


def reject_constant(token):
    raise ValueError("nonstandard JSON constant")


def load(path):
    with open(path,"rb") as f:
        raw = f.read(MAX_BYTES+1)
    require(len(raw)<=MAX_BYTES, "input byte cap exceeded")
    return json.loads(raw.decode("utf-8"),object_pairs_hook=unique_keys,
                      parse_constant=reject_constant)


def main():
    try:
        require(len(sys.argv)==2, "usage: verify.py certificate.json")
        result = verify(load(sys.argv[1]))
        print(json.dumps(result,sort_keys=True))
        return 0 if result["status"]=="CERTIFIED_IDENTITY" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError) as exc:
        print(json.dumps({"schema":SCHEMA,"status":"REJECTED","reason":str(exc),
            "identity_only":True,"parameterization_provenance_verified":False,
            "upstream_mapping_verified":False,"full_certificate_verified":False},
            sort_keys=True))
        return 2


if __name__ == "__main__":
    sys.exit(main())

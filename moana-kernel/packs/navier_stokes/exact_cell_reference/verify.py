#!/usr/bin/env python3
"""Preflight-only exact normalized cell reference verifier."""
import hashlib
import json
import sys
from bernstein_cell_bound import require,unique_keys
from cell_tail_budget_link import verify as budget_verify
from cell_rational_mode_block import verify as energy_verify

SCHEMA="navier_stokes.exact_cell_reference.v1"
MAX_BYTES=65536
VERIFIERS={"tail-budget":budget_verify,"scaled-mode-energy":energy_verify}


def reject_constant(token):
    raise ValueError("nonstandard JSON constant")


def decode(raw):
    require(len(raw)<=MAX_BYTES,"input byte cap exceeded")
    return json.loads(raw.decode("utf-8"),object_pairs_hook=unique_keys,
                      parse_constant=reject_constant)


def verify(data):
    require(type(data) is dict and set(data)=={"schema","kind","certificate"},"invalid envelope")
    require(data["schema"]==SCHEMA,"unknown schema")
    kind=data["kind"]
    require(type(kind) is str and kind in VERIFIERS,"unknown reference gate")
    digest=hashlib.sha256(json.dumps(data,sort_keys=True,separators=(",",":"),
                                   ensure_ascii=True,allow_nan=False).encode("ascii")).hexdigest()
    require(len(json.dumps(data,separators=(",",":"),ensure_ascii=True))<=MAX_BYTES,
            "canonical input cap exceeded")
    r=VERIFIERS[kind](data["certificate"])
    require(r["status"] in ("CERTIFIED","FAILED"),"unexpected gate status")
    return dict(schema=SCHEMA,kind=kind,canonical_input_sha256=digest,
                status="REFERENCE_CHECK_PASSED" if r["status"]=="CERTIFIED" else "FAILED",
                upstream_mapping_verified=False,full_certificate_verified=False,
                dispatch_authorized=False,result=r)


def main():
    try:
        require(len(sys.argv)==2,"usage: verify.py certificate.json")
        with open(sys.argv[1],"rb") as f:
            data=decode(f.read(MAX_BYTES+1))
        r=verify(data)
        print(json.dumps(r,sort_keys=True))
        return 0 if r["status"]=="REFERENCE_CHECK_PASSED" else 1
    except (ValueError,ZeroDivisionError,OSError,RecursionError,KeyError,TypeError,IndexError) as e:
        print(json.dumps(dict(schema=SCHEMA,status="REJECTED",reason=str(e),
            upstream_mapping_verified=False,full_certificate_verified=False,
            dispatch_authorized=False),sort_keys=True))
        return 2

if __name__=="__main__":
    sys.exit(main())

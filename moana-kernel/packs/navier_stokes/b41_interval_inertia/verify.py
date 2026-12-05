#!/usr/bin/env python3
"""Manual reference-only B.41 receipt; never admits or dispatches a job."""
import hashlib
import json
import re
import sys
from fractions import Fraction
from pathlib import Path
from b41_interval_schur_inertia import certify

SCHEMA = "b41-interval-inertia-v1"
MAX_BYTES = 32768
RATIONAL = re.compile(r"(?:0|-?[1-9][0-9]{0,11})(?:/[1-9][0-9]{0,11})?")
FIELDS = {"schema_version", "diagonal", "box", "allowed_bad_index", "tau"}


def unique(pairs):
    result = {}
    for k,v in pairs:
        if k in result:
            raise ValueError("duplicate JSON key")
        result[k] = v
    return result


def bad_number(_):
    raise ValueError("floating-point and nonfinite JSON forbidden")


def small_int(s):
    if len(s) > 3:
        raise ValueError("integer token too long")
    return int(s)


def rational(s):
    if type(s) is not str or not RATIONAL.fullmatch(s) or str(Fraction(s)) != s:
        raise ValueError("bounded canonical rational string required")
    return s


def array(x, lo, hi):
    if type(x) is not list or not lo <= len(x) <= hi:
        raise ValueError("invalid array shape")
    return x


def verify_bytes(raw):
    if type(raw) is not bytes or len(raw) > MAX_BYTES:
        raise ValueError("invalid or oversized receipt")
    try:
        doc = json.loads(raw.decode("utf-8"), object_pairs_hook=unique,
                         parse_float=bad_number, parse_constant=bad_number,
                         parse_int=small_int)
    except RecursionError as exc:
        raise ValueError("excessive JSON nesting") from exc
    if type(doc) is not dict or set(doc) != FIELDS:
        raise ValueError("invalid receipt fields")
    if doc["schema_version"] != SCHEMA:
        raise ValueError("unsupported schema")
    d = [rational(s) for s in array(doc["diagonal"],1,8)]
    n = len(d)
    b = doc["allowed_bad_index"]
    if type(b) is not int or not 0 <= b < n:
        raise ValueError("invalid allowed bad index")
    Y = []
    for row in array(doc["box"],n,n):
        Y.append([[rational(v) for v in array(pair,2,2)]
                  for pair in array(row,0,4)])
    tau = rational(doc["tau"])
    result = certify(d,Y,b,tau)
    ok = result["pass"]
    return {
        "status":"reference-only-verified" if ok else "inconclusive",
        "input_sha256":hashlib.sha256(raw).hexdigest(),
        "normalized_b41_bound_assumed":True,
        "upstream_mapping_verified":False,
        "dispatch_authorized":False,
        "required_positive_dimension":n-b,
        "certified_positive_dimension_lower":max(0,n-result["bad_index_upper"]),
        "bad_index_upper":result["bad_index_upper"],
        "direct_bad_upper":result["direct_bad_upper"],
        "schur_bad_upper":result["schur_bad_upper"],
        "margin_coefficient":str(1-Fraction(tau)),
    }


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("usage: verify.py RECEIPT.json",file=sys.stderr)
        return 1
    try:
        with Path(args[0]).open("rb") as f:
            raw = f.read(MAX_BYTES+1)
        result = verify_bytes(raw)
    except (ValueError, OSError, UnicodeError) as exc:
        print(json.dumps({"status":"invalid","dispatch_authorized":False,
                          "error":str(exc)}),file=sys.stderr)
        return 1
    print(json.dumps(result,sort_keys=True))
    return 0 if result["status"]=="reference-only-verified" else 2


if __name__ == "__main__":
    raise SystemExit(main())

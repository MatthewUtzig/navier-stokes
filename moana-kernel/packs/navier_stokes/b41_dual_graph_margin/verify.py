#!/usr/bin/env python3
"""Bounded manual verifier for a strictly positive B.41 projected-box margin."""
import hashlib
import json
import re
import sys
from fractions import Fraction as F
from check_b41_dual_graph_switching import check

MAX_BYTES = 65536
RATIONAL = re.compile(r"(?:0|-?[1-9][0-9]{0,23})(?:/[1-9][0-9]{0,23})?")
FIELDS = {"schema_version", "G", "R", "metric_diagonal", "eta", "max_block_tests"}


def unique(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError("duplicate JSON key")
        out[k] = v
    return out


def bad_number(_):
    raise ValueError("floats and nonfinite numbers forbidden")


def rational(x):
    if not isinstance(x, str) or not RATIONAL.fullmatch(x):
        raise ValueError("bounded rational string required")
    return F(x)


def vector(x, n):
    if not isinstance(x, list) or len(x) != n:
        raise ValueError("invalid vector dimensions")
    return [rational(v) for v in x]


def verify_bytes(raw):
    if not isinstance(raw, bytes) or len(raw) > MAX_BYTES:
        raise ValueError("invalid or oversized receipt")
    doc = json.loads(raw.decode("utf-8"), object_pairs_hook=unique,
                     parse_float=bad_number, parse_constant=bad_number)
    if not isinstance(doc, dict) or set(doc) != FIELDS:
        raise ValueError("unexpected receipt fields")
    if doc["schema_version"] != "b41-dual-graph-margin-v1":
        raise ValueError("unsupported schema")
    metric = doc["metric_diagonal"]
    if not isinstance(metric, list) or not 1 <= len(metric) <= 12:
        raise ValueError("invalid dimension")
    n = len(metric)
    w = vector(metric, n)
    eta = rational(doc["eta"])
    if min(w) <= 0 or eta <= 0:
        raise ValueError("strictly positive metric and eta required")
    g, r = doc["G"], doc["R"]
    if not isinstance(g, list) or len(g) != n:
        raise ValueError("invalid G dimensions")
    if not isinstance(r, list) or len(r) > 24:
        raise ValueError("invalid R dimensions")
    G = [vector(row, n) for row in g]
    R = [vector(row, n) for row in r]
    if any(x < 0 for row in R for x in row):
        raise ValueError("R must be entrywise nonnegative")
    cap = doc["max_block_tests"]
    if type(cap) is not int or not 1 <= cap <= 128:
        raise ValueError("invalid block budget")
    B = [[sum(row[i]*row[j] for row in R) for j in range(n)] for i in range(n)]
    for i in range(n):
        G[i][i] -= eta*w[i]
    status, planned = check(G, B, cap)
    if status != "positive":
        raise ValueError(f"strict projected margin not certified: {status}")
    return {"status":"reference-only-verified", "upstream_mapping_verified":False,
            "normalized_b41_bound_assumed":True, "dispatch_authorized":False,
            "dimension":n, "eta":str(eta), "block_tests":planned,
            "input_sha256":hashlib.sha256(raw).hexdigest()}


def main():
    try:
        raw = sys.stdin.buffer.read(MAX_BYTES + 1)
        print(json.dumps(verify_bytes(raw), sort_keys=True))
    except (ValueError, TypeError, UnicodeError, ZeroDivisionError, RecursionError) as e:
        print("receipt rejected: " + str(e), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

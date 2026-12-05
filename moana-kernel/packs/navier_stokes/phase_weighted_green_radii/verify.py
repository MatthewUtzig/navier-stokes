#!/usr/bin/env python3
"""Exact scalar arithmetic only; never grants execution or worker admission."""
import argparse
import json
import re
import sys
from fractions import Fraction as Q
from pathlib import Path

CID = "ns.dss.phase-weighted-green-radii.v1"
SCHEMA = "moana.kernel.certificate.v1"
MAX_BYTES = 131072
MAX_CELLS = 128
RAT = re.compile(r"(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?\Z")
HASH = re.compile(r"[0-9a-f]{64}\Z")

def keys(obj, expected):
    if type(obj) is not dict or set(obj) != set(expected):
        raise ValueError("unexpected or missing object keys")

def rat(x, positive=False):
    if type(x) is not str or len(x) > 128 or not RAT.fullmatch(x):
        raise ValueError("expected bounded nonnegative rational string")
    y = Q(x)
    if str(y) != x or (positive and y <= 0):
        raise ValueError("noncanonical rational or nonpositive bound")
    return y

def verify(data):
    keys(data, ("schema_version","certificate_id","domain_id","period","delta_lower",
                "cells","ceilings","radius","evidence","example_only"))
    if (data["schema_version"], data["certificate_id"], data["domain_id"]) != (
            SCHEMA,CID,"pde.navier-stokes"):
        raise ValueError("unsupported certificate identity")
    if type(data["example_only"]) is not bool:
        raise ValueError("example_only must be boolean")
    ev = data["evidence"]
    keys(ev, ("profile_sha256","bounds_sha256","bound_method"))
    for k in ("profile_sha256","bounds_sha256"):
        if type(ev[k]) is not str or not HASH.fullmatch(ev[k]):
            raise ValueError("invalid evidence hash syntax")
    allowed = ("synthetic-example",) if data["example_only"] else (
        "exact-analytic","arb-interval","flint-interval")
    if ev["bound_method"] not in allowed:
        raise ValueError("incompatible bound method")
    S, d, R = (rat(data[k], True) for k in ("period","delta_lower","radius"))
    cells = data["cells"]
    if type(cells) is not list or not 1 <= len(cells) <= MAX_CELLS:
        raise ValueError("invalid cell count")
    cursor = Q(0)
    e2 = b2 = g2 = Q(0)
    for cell in cells:
        keys(cell, ("start","end","J_upper","B_norm_sq_upper",
                    "Q_norm_sq_upper","residual_norm_sq_upper"))
        s,t = rat(cell["start"]),rat(cell["end"])
        if s != cursor or not s < t <= S:
            raise ValueError("cells must partition [0,period] exactly")
        cursor = t
        W = rat(cell["J_upper"], True)/d**2
        dt = t-s
        e2 += dt*rat(cell["residual_norm_sq_upper"])
        b2 += dt*rat(cell["B_norm_sq_upper"])*W
        g2 += dt*rat(cell["Q_norm_sq_upper"])*W**2
    if cursor != S:
        raise ValueError("incomplete period")
    bounds = data["ceilings"]
    keys(bounds, ("E","beta","gamma"))
    E,b,g = (rat(bounds[k]) for k in ("E","beta","gamma"))
    ceiling_ok = E*E >= e2 and b*b >= b2 and g*g >= g2
    invariant = R-E-b*R-g*R*R
    contraction = 1-b-2*g*R
    passed = ceiling_ok and invariant >= 0 and contraction > 0
    status = ("example-only-" if data["example_only"] else "conditional-")
    status += "gate-satisfied" if passed else "gate-not-satisfied"
    return {"schema_version":"moana.kernel.certificate-result.v1",
            "certificate_id":CID, "status":status, "example_only":data["example_only"],
            "computed_squared_upper":{"E":str(e2),"beta":str(b2),"gamma":str(g2)},
            "ceilings_verified_against_cells":ceiling_ok,
            "invariance_margin":str(invariant),"strict_contraction_margin":str(contraction),
            "input_bounds_independently_validated":False,"source_hashes_rehashed":False,
            "dispatch_authorized":False,"profile_existence_certified":False}

def no_duplicate(pairs):
    obj = {}
    for k,v in pairs:
        if k in obj:
            raise ValueError("duplicate JSON key")
        obj[k] = v
    return obj

def load_bytes(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError("certificate too large")
    return json.loads(raw, object_pairs_hook=no_duplicate)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("certificate", type=Path)
    a = p.parse_args()
    try:
        with a.certificate.open("rb") as f:
            result = verify(load_bytes(f.read(MAX_BYTES+1)))
    except (OSError,ValueError,TypeError,RecursionError) as exc:
        print("invalid certificate: "+str(exc),file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True, indent=2))
    return 0 if result["status"].endswith("-gate-satisfied") else 1

if __name__ == "__main__":
    raise SystemExit(main())

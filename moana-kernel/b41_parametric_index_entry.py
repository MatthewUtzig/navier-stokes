#!/usr/bin/env python3
"""Bounded offline adapter for conditional B.41 parametric index checks."""
from fractions import Fraction
import hashlib
import json
import re
import sys

from check_b41_affine_row_face_min import certify as certify_box
from check_b41_polynomial_rank_event import certify_affine

MAX_INPUT=32768
RATIONAL=re.compile(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?\Z")
SCHEMA="moana.kernel.b41.parametric-index.v1"
COMMON={"schema","example_only","mode","d","A","b","tau"}
EXTRA={"affine-row-box":{"row","slopes","bounds"},
       "affine-matrix-line":{"B","interval"}}


def fraction(x):
    if type(x) is not str or len(x)>80 or not RATIONAL.fullmatch(x):
        raise ValueError("expected bounded canonical rational")
    q=Fraction(x)
    if str(q)!=x or max(abs(q.numerator).bit_length(),q.denominator.bit_length())>128:
        raise ValueError("noncanonical or oversized rational")
    return q


def unique(pairs):
    d={}
    for k,v in pairs:
        if k in d:
            raise ValueError("duplicate JSON key")
        d[k]=v
    return d


def reject_constant(x):
    raise ValueError("nonfinite JSON constant")


def vector(x,n):
    if type(x) is not list or len(x)!=n:
        raise ValueError("incorrect vector length")
    return [fraction(v) for v in x]


def matrix(x,n,m):
    if type(x) is not list or len(x)!=n:
        raise ValueError("incorrect matrix row count")
    return [vector(v,m) for v in x]


def witness_line(w):
    if w["kind"]=="rational":
        return {"kind":"rational-parameters","parameters":[str(w["t"])],
                "positive_index":w["index"]}
    if w["kind"]=="algebraic":
        return {"kind":"algebraic-rank-event",
                "polynomial_ascending":[str(x) for x in w["polynomial"]],
                "isolating_interval":[str(x) for x in w["interval"]],
                "coefficient_signs":list(w["coefficient_signs"]),
                "positive_index":w["index"]}
    raise ArithmeticError("unexpected witness type")


def verify(raw):
    if type(raw) is not bytes or len(raw)>MAX_INPUT:
        raise ValueError("input byte cap")
    x=json.loads(raw,object_pairs_hook=unique,parse_constant=reject_constant)
    if type(x) is not dict or type(x.get("mode")) is not str or x["mode"] not in EXTRA:
        raise ValueError("mode")
    mode=x["mode"]
    if set(x)!=COMMON|EXTRA[mode] or x["schema"]!=SCHEMA or type(x["example_only"]) is not bool:
        raise ValueError("input fields or schema")
    max_n,max_m=(12,12) if mode=="affine-row-box" else (5,8)
    if type(x["d"]) is not list or not 1<=len(x["d"])<=max_n:
        raise ValueError("diagonal size")
    n=len(x["d"]); d=vector(x["d"],n); tau=fraction(x["tau"]); b=x["b"]
    if min(d)<=0 or not 0<tau<=1 or type(b) is not int or not 0<=b<n:
        raise ValueError("metric, threshold or budget")
    A=x["A"]
    if type(A) is not list or len(A)!=n or type(A[0]) is not list or not 1<=len(A[0])<=max_m:
        raise ValueError("matrix shape")
    m=len(A[0]); A=matrix(A,n,m)
    if mode=="affine-row-box":
        row=x["row"]; bounds=x["bounds"]
        if type(row) is not int or not 0<=row<n or type(bounds) is not list or not 1<=len(bounds)<=4:
            raise ValueError("row or parameter count")
        p=len(bounds); bounds=[vector(v,2) for v in bounds]
        if any(lo>hi for lo,hi in bounds):
            raise ValueError("reversed interval")
        slopes=matrix(x["slopes"],p,m)
        args=(d,A,slopes,row,bounds,b,tau)
    else:
        B=matrix(x["B"],n,m); lo,hi=vector(x["interval"],2)
        if lo>hi:
            raise ValueError("reversed interval")
        args=(d,A,B,lo,hi,b,tau)
    w=None
    try:
        if mode=="affine-row-box":
            ok,v=certify_box(*args)
            if not ok:
                w={"kind":"rational-parameters","parameters":[str(t) for t in v],
                   "positive_index":None}
        else:
            ok,v=certify_affine(*args)
            if not ok:
                w=witness_line(v)
        status=("example-only-positive-index-certified" if x["example_only"]
                else "conditional-positive-index-certified") if ok else "lower-form-index-failure"
    except OverflowError:
        status="inconclusive-budget"
        w=None
    return {"schema":"moana.kernel.b41.parametric-index-result.v1",
            "mode":mode,"example_only":x["example_only"],"status":status,
            "required_positive_index":n-b,"requested_metric_margin":str(1-tau),
            "witness":w,"input_sha256":hashlib.sha256(raw).hexdigest(),
            "input_bounds_independently_validated":False,
            "upstream_certificate_verified":False,"dispatch_authorized":False}


def main():
    try:
        result=verify(sys.stdin.buffer.read(MAX_INPUT+1))
    except (ValueError,TypeError,ArithmeticError,RecursionError) as exc:
        print(f"rejected: {exc}",file=sys.stderr)
        return 2
    print(json.dumps(result,sort_keys=True,allow_nan=False))
    return 0


if __name__=="__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Offline, bounded JSON adapter for the exact-rational B.41 witness."""
from fractions import Fraction
import json
import re
import sys

from check_b41_exterior_witness import witness_certificate
from check_b41_exterior_quotient import quotient_certificate

MAX_INPUT = 32768
RATIONAL = re.compile(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?\Z")
KEYS = {"example_only", "d", "lo", "hi", "b", "witness", "tau"}


def fraction(value):
    if type(value) is not str or len(value) > 156 or not RATIONAL.fullmatch(value):
        raise ValueError("expected bounded canonical rational string")
    x = Fraction(value)
    if str(x) != value or max(abs(x.numerator).bit_length(), x.denominator.bit_length()) > 256:
        raise ValueError("noncanonical or oversized rational")
    return x


def unique(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError("duplicate JSON key")
        out[k] = v
    return out


def matrix(value, n, m):
    if type(value) is not list or len(value) != n:
        raise ValueError("incorrect row count")
    if any(type(row) is not list or len(row) != m for row in value):
        raise ValueError("incorrect column count")
    return [[fraction(x) for x in row] for row in value]


def verify(raw):
    if type(raw) is not bytes or len(raw) > MAX_INPUT:
        raise ValueError("input exceeds byte cap")
    data = json.loads(raw, object_pairs_hook=unique)
    if type(data) is not dict or set(data) != KEYS or type(data["example_only"]) is not bool:
        raise ValueError("unexpected input fields")
    d = data["d"]
    if type(d) is not list or not 2 <= len(d) <= 6:
        raise ValueError("expected 2..6 diagonal entries")
    n = len(d)
    b = data["b"]
    if type(b) is not int or not 1 <= b < n:
        raise ValueError("invalid positive-index budget")
    lo = data["lo"]
    if type(lo) is not list or not lo or type(lo[0]) is not list:
        raise ValueError("expected rectangular interval box")
    m = len(lo[0])
    if not 1 <= m <= 6:
        raise ValueError("column count must be 1..6")
    tau = fraction(data["tau"])
    d, lo, hi = [fraction(x) for x in d], matrix(lo, n, m), matrix(data["hi"], n, m)
    certified, E, L = witness_certificate(d, lo, hi, b, matrix(data["witness"], n, b), tau)
    criterion, S = "none", None
    if m <= b:
        criterion = "rank"
    elif E < tau**(b+1):
        criterion = "exterior"
    elif E < tau*L:
        criterion = "leading-product"
    elif certified:
        # Recover the exact aggregate receipt only when needed.
        _, E2, _, S = quotient_certificate(d, lo, hi, b, tau)
        if E2 != E or not (b+1)*E < tau*S:
            raise ValueError("inconsistent aggregate receipt")
        criterion = "aggregate"
    if certified != (criterion != "none"):
        raise ValueError("inconsistent certification status")
    status = ("example-only-positive-index-certified" if data["example_only"]
              else "conditional-positive-index-certified") if certified else "inconclusive"
    return {"example_only": data["example_only"], "status": status, "criterion": criterion,
            "required_positive_index": n-b, "exterior_moment_upper": str(E),
            "leading_product_lower": str(L), "aggregate_moment_lower": None if S is None else str(S),
            "requested_metric_margin": str(1-tau),
            "input_bounds_independently_validated": False,
            "upstream_certificate_verified": False, "dispatch_authorized": False}


def main():
    try:
        result = verify(sys.stdin.buffer.read(MAX_INPUT+1))
    except (ValueError, TypeError, OverflowError, RecursionError) as exc:
        print(f"rejected: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

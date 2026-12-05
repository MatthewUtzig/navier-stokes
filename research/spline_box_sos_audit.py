#!/usr/bin/env python3
"""Exact rational rectangular preordering witnesses for Appendix B weights."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

from spline_polynomial_join_audit import (
    MAX_BYTES, half, keys, polynomial, rational, require, unique,
)
from spline_weight_predicates_audit import POLICY, positivity, verify_weight

SCHEMA = "navier_stokes.spline_weight_box_sos.v1"
MAX_SQUARES = 512
MAX_CELL_SQUARES = 32
MAX_SQUARE_MONOMIALS = 16
MAX_SQUARE_DEGREE = 8


def clean(p):
    return {ij: c for ij, c in p.items() if c}


def mul(p, q):
    out = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            ij = i+k, j+l
            out[ij] = out.get(ij, F(0)) + a*b
    return clean(out)


def box_factors(box):
    a, b, c, d = box
    require(a < b and c < d, "degenerate SOS box")
    return [
        {(1, 0): F(1), (0, 0): -a},
        {(1, 0): F(-1), (0, 0): b},
        {(0, 1): F(1), (0, 0): -c},
        {(0, 1): F(-1), (0, 0): d},
    ]


def check_sos(poly, box, raw, squares):
    """Prove P = sum lambda * product(g_i) * Q**2 on this exact box."""
    require(type(raw) is list and len(raw) <= MAX_CELL_SQUARES,
            "invalid SOS term count")
    factors = box_factors(box)
    out = {}
    for term in raw:
        squares[0] += 1
        require(squares[0] <= MAX_SQUARES, "global SOS term budget exceeded")
        require(type(term) is list and len(term) == 3, "invalid SOS term")
        lam_raw, mask, q_raw = term
        lam = rational(lam_raw)
        require(lam > 0, "SOS multiplier must be positive")
        require(type(mask) is int and 0 <= mask < 16, "invalid box factor mask")
        require(type(q_raw) is list and len(q_raw) <= MAX_SQUARE_MONOMIALS,
                "SOS monomial budget exceeded")
        q = clean(polynomial(q_raw))
        require(bool(q), "zero square must be omitted")
        require(all(max(ij) <= MAX_SQUARE_DEGREE for ij in q),
                "SOS square degree exceeded")
        v = mul(q, q)
        for k, g in enumerate(factors):
            if mask & (1 << k):
                v = mul(v, clean(g))
        for ij, coeff in v.items():
            out[ij] = out.get(ij, F(0)) + lam*coeff
    require(clean(out) == clean(poly), "SOS polynomial identity mismatch")
    return F(0)


def flatten_witnesses(raw, parsed):
    t, x, _ = parsed
    require(type(raw) is list and len(raw) == len(t)-1,
            "incomplete SOS time witness rows")
    result = []
    for row in raw:
        require(type(row) is list and len(row) == len(x)-1,
                "incomplete SOS height witnesses")
        result.extend(row)
    return result


def verify_sos_weight(data):
    keys(data, "schema weight upper_witnesses lower_witnesses", "SOS weight")
    require(data["schema"] == SCHEMA, "unsupported SOS weight schema")
    weight = data["weight"]
    keys(weight, "schema kind decay central_radius max_subdivision_depth chart",
         "weight")
    kind = weight["kind"]
    require(type(kind) is str and kind in POLICY and POLICY[kind][3],
            "SOS witness only for fields requiring nonnegativity")
    chart = weight["chart"]
    keys(chart, "schema join_order upper lower", "chart")
    witnesses = []
    for side in ("upper", "lower"):
        witnesses.extend(flatten_witnesses(data[side+"_witnesses"],
                                           half(chart[side])))
    squares = [0]
    methods = {"sos": 0, "bernstein": 0}
    cursor = 0

    def prove_cell(poly, box, depth, counter):
        nonlocal cursor
        require(cursor < len(witnesses), "missing positivity witness")
        w = witnesses[cursor]
        cursor += 1
        require(type(w) is dict, "invalid cell positivity witness")
        if w.get("method") == "sos":
            keys(w, "method terms", "SOS witness")
            methods["sos"] += 1
            return check_sos(poly, box, w["terms"], squares)
        keys(w, "method", "Bernstein witness")
        require(w["method"] == "bernstein", "unknown positivity method")
        methods["bernstein"] += 1
        return positivity(poly, box, depth, counter)

    report = verify_weight(weight, _prove_cell=prove_cell)
    require(cursor == len(witnesses), "unused positivity witnesses")
    report["positivity_methods"] = methods
    report["sos_squares_checked"] = squares[0]
    return report


def main(argv):
    try:
        require(len(argv) == 1, "provide exactly one normalized SOS weight JSON file")
        with Path(argv[0]).open("rb") as f:
            raw = f.read(MAX_BYTES+1)
        require(len(raw) <= MAX_BYTES, "input byte budget exceeded")
        report = verify_sos_weight(json.loads(raw, object_pairs_hook=unique))
    except (ValueError, ZeroDivisionError, OSError, RecursionError) as exc:
        print(json.dumps({"status": "rejected-or-unresolved", "error": str(exc)}))
        return 2
    print(json.dumps(report, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

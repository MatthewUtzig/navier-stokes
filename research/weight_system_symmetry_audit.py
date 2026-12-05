#!/usr/bin/env python3
"""Normalized rational IsWeightValues / IsFlipClosedValues reference checker."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

from spline_polynomial_join_audit import (
    MAX_BYTES, MAX_CELLS, half, keys, mesh, rational, require, unique,
)
from spline_weight_predicates_audit import verify_weight
from spline_box_sos_audit import SCHEMA as SOS_SCHEMA, verify_sos_weight

SCHEMA = "navier_stokes.weight_system.v1"
MAX_FIELDS = 8
MAX_EXCEPTIONS = 1024
MAX_INT = 2**31-1
MAX_STEP_VALUES = 4096
EPS_STEPS = ("share1", "share2", "len", "t0", "t1", "t2", "t3", "scale")
MU_STEPS = ("share", "t4")


def integer(v):
    require(type(v) is int and abs(v) <= MAX_INT, "invalid bounded integer")
    return v


def label(v):
    require(type(v) is list and len(v) == 2, "invalid Fourier label")
    return integer(v[0]), integer(v[1])


def flip(v):
    return v[0], -v[1]


def neg(v):
    return -v[0], -v[1]


def field_list(raw, name, minimum=0):
    require(type(raw) is list and minimum <= len(raw) <= MAX_FIELDS,
            f"invalid {name} count")
    return raw


def norm_half(raw):
    t, x, p = half(raw)
    cells = tuple(tuple(tuple(sorted((ij,c) for ij,c in q.items() if c))
                        for q in row) for row in p)
    return tuple(t), tuple(x), cells


def scalar(raw, kind, radius, budget):
    require(type(raw) is dict, "invalid scalar weight")
    is_sos = raw.get("schema") == SOS_SCHEMA
    if is_sos:
        report = verify_sos_weight(raw)
        w = raw["weight"]
    else:
        report = verify_weight(raw)
        w = raw
    require(report["kind"] == kind, "wrong scalar field kind")
    if kind in ("strain", "vorticity"):
        require(rational(w["central_radius"]) == radius,
                "inconsistent common central radius")
    budget["scalar_fields"] += 1
    budget["bernstein_boxes"] += report["bernstein_boxes_checked"]
    budget["sos_squares"] += report.get("sos_squares_checked", 0)
    require(budget["bernstein_boxes"] <= 8192 and budget["sos_squares"] <= 2048,
            "aggregate positivity budget exceeded")
    return w["decay"], norm_half(w["chart"]["upper"]), norm_half(w["chart"]["lower"])


def mirror_scalar(s):
    return s[0], s[2], s[1]


def step(raw, budget):
    keys(raw, "t_breaks x_breaks upper lower decay", "step")
    t, x = mesh(raw["t_breaks"]), mesh(raw["x_breaks"])
    nt, nx = len(t)-1, len(x)-1
    require(nt*nx <= MAX_CELLS, "step cell budget exceeded")
    decay = integer(raw["decay"])

    def table(a):
        require(type(a) is list and len(a) == nt, "incomplete step time rows")
        out = []
        for row in a:
            require(type(row) is list and len(row) == nx,
                    "incomplete step height columns")
            vals = tuple(rational(v) for v in row)
            require(all(v > 0 for v in vals), "step value not strictly positive")
            budget["step_values"] += len(vals)
            require(budget["step_values"] <= MAX_STEP_VALUES,
                    "aggregate step budget exceeded")
            out.append(vals)
        return tuple(out)
    return tuple(t), tuple(x), decay, table(raw["upper"]), table(raw["lower"])


def mirror_step(s):
    return s[:3] + (s[4], s[3])


def modes(raw):
    keys(raw, "default exceptions", "mode set")
    require(type(raw["default"]) is bool, "mode membership default must be boolean")
    r = raw["exceptions"]
    require(type(r) is list and len(r) <= MAX_EXCEPTIONS, "mode exception budget")
    s = frozenset(label(v) for v in r)
    require(len(s) == len(r), "duplicate mode exception")
    return raw["default"], s


def piece(raw, kind, radius, budget):
    names = EPS_STEPS if kind == "eps" else MU_STEPS
    keys(raw, "modes weight " + " ".join(names) + (" eta" if kind == "mu" else ""),
         kind + " piece")
    eta = rational(raw["eta"]) if kind == "mu" else None
    if eta is not None:
        require(eta > 0, "mu eta not positive")
    return (modes(raw["modes"]), scalar(raw["weight"], kind, radius, budget),
            tuple(step(raw[name], budget) for name in names), eta)


def mirror_piece(p):
    mode, s, steps, eta = p
    return ((mode[0], frozenset(map(flip, mode[1]))), mirror_scalar(s),
            tuple(map(mirror_step, steps)), eta)


def class_map(raw, n):
    keys(raw, "default exceptions", "class map")
    def index(v):
        v = integer(v)
        require(0 <= v < n, "class index out of bounds")
        return v
    default = index(raw["default"])
    rr = raw["exceptions"]
    require(type(rr) is list and len(rr) <= MAX_EXCEPTIONS, "class exception budget")
    tab = {}
    for item in rr:
        require(type(item) is list and len(item) == 2, "invalid class exception")
        k, v = label(item[0]), index(item[1])
        require(k not in tab and v != default, "duplicate or redundant class exception")
        tab[k] = v
    return default, tab


def check_class_symmetry(classes, default, tab):
    # Every label outside S union f(S) has default at both ends.
    require(classes[default] == tuple(map(mirror_scalar, classes[default])),
            "default class not flip closed")
    for f, mirrored in ((neg, False), (flip, True)):
        support = set(tab) | {f(k) for k in tab}
        for k in support:
            lhs = classes[tab.get(f(k), default)]
            rhs = classes[tab.get(k, default)]
            if mirrored:
                rhs = tuple(map(mirror_scalar, rhs))
            require(lhs == rhs, "class flip mismatch" if mirrored else "class negation mismatch")


def check_piece_permutation(raw, pieces, name):
    n = len(pieces)
    require(type(raw) is list and len(raw) == n, f"invalid {name} permutation")
    p = [integer(v) for v in raw]
    require(sorted(p) == list(range(n)), f"{name} not a permutation")
    for i, j in enumerate(p):
        require(pieces[j] == mirror_piece(pieces[i]), f"{name} mirror mismatch")


def verify_system(data):
    keys(data, "schema chart_params central_radius c c_mu classes class_of eps mu eps_mirror mu_mirror",
         "weight system")
    require(data["schema"] == SCHEMA, "unsupported weight-system schema")
    p = data["chart_params"]
    keys(p, "L0 rc eps m", "chart params")
    require(rational(p["L0"]) > 0 and rational(p["rc"]) > 0
            and 0 < rational(p["eps"]) < F(1,8) and integer(p["m"]) > 0,
            "invalid chart parameters")
    radius = rational(data["central_radius"])
    require(0 < radius <= 1, "invalid central radius")
    require(0 < rational(data["c"]) < 1 and 0 < rational(data["c_mu"]) < 1,
            "coercivity constants outside (0,1)")
    budget = {"scalar_fields": 0, "bernstein_boxes": 0,
              "sos_squares": 0, "step_values": 0}
    classes = []
    for q in field_list(data["classes"], "class", 1):
        keys(q, "strain vorticity", "class")
        classes.append(tuple(scalar(q[k], k, radius, budget)
                             for k in ("strain", "vorticity")))
    default, tab = class_map(data["class_of"], len(classes))
    check_class_symmetry(classes, default, tab)
    for kind in ("eps", "mu"):
        pieces = [piece(v, kind, radius, budget)
                  for v in field_list(data[kind], kind)]
        check_piece_permutation(data[kind+"_mirror"], pieces, kind)
    return {"status": "reference-only-verified",
            "normalized_weight_values_verified": True,
            "normalized_flip_closed_values_verified": True,
            "class_count": len(classes), "class_exceptions": len(tab),
            "eps_count": len(data["eps"]), "mu_count": len(data["mu"]),
            **budget, "upstream_mapping_verified": False,
            "weight_instance_verified": False, "full_certificate_verified": False}


def main(argv):
    try:
        require(len(argv) == 1, "provide exactly one weight-system JSON file")
        with Path(argv[0]).open("rb") as f:
            raw = f.read(MAX_BYTES+1)
        require(len(raw) <= MAX_BYTES, "input byte budget exceeded")
        report = verify_system(json.loads(raw, object_pairs_hook=unique))
    except (ValueError, ZeroDivisionError, OSError, RecursionError) as exc:
        print(json.dumps({"status": "rejected-or-unresolved", "error": str(exc)}))
        return 2
    print(json.dumps(report, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

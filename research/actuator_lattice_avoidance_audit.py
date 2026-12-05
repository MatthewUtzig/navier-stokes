#!/usr/bin/env python3
"""Exact finite-exception actuator-lattice avoidance in Appendix B."""
import json
import sys
from pathlib import Path

from spline_polynomial_join_audit import MAX_BYTES, keys, require, unique
from weight_system_symmetry_audit import integer, label, modes, verify_system

SCHEMA = "navier_stokes.actuator_lattice_avoidance.v1"
MAX_ACTUATORS = 32
MAX_ACTUATOR_LABELS = 4096


def harmonic(m, pq):
    p, q = pq
    return p+q, m*(p-q)


def lattice_preimage(m, J, xi):
    """Inverse square coordinates p=j, q=j-i, or None outside H."""
    k, ell = xi
    if ell % m:
        return None
    i = ell // m
    if (k+i) % 2:
        return None
    p, q = (k+i)//2, (k-i)//2
    return (p, q) if abs(p) <= J and abs(q) <= J else None


def forbidden_witness(m, J, mode_set):
    """A harmonic in H intersect T, or None iff H avoids T."""
    default, exc = mode_set
    inside = {pq for xi in exc if (pq := lattice_preimage(m, J, xi)) is not None}
    if not default:
        return harmonic(m, min(inside)) if inside else None
    side = 2*J+1
    cardinality = side*side
    if len(inside) == cardinality:
        return None
    # Among the first len(inside)+1 points at least one is not excluded.
    # This never loops over a huge Fourier box.
    for k in range(len(inside)+1):
        p, q = divmod(k, side)
        pq = (p-J, q-J)
        if pq not in inside:
            return harmonic(m, pq)
    raise AssertionError("pigeonhole invariant")


def verify_actuator(data):
    keys(data, "schema weight_system azimuth_order jmax actuator_modes",
         "actuator lattice")
    require(data["schema"] == SCHEMA, "unsupported actuator-lattice schema")
    m, J = integer(data["azimuth_order"]), integer(data["jmax"])
    require(m > 0 and J >= 0, "invalid azimuth order or cutoff")
    raw = data["actuator_modes"]
    require(type(raw) is list and len(raw) <= MAX_ACTUATORS,
            "invalid actuator count")
    count = 0
    for a in raw:
        require(type(a) is list, "invalid actuator mode collection")
        count += len(a)
        require(count <= MAX_ACTUATOR_LABELS, "actuator label budget exceeded")
        ls = [label(v) for v in a]
        require(len(set(ls)) == len(ls), "duplicate actuator label")
        for i, j in ls:
            require(abs(j) <= J and abs(j-i) <= J,
                    "actuator label outside cutoff")

    w = data["weight_system"]
    report = verify_system(w)
    pieces_checked = 0
    for name in ("eps", "mu"):
        for index, piece in enumerate(w[name]):
            witness = forbidden_witness(m, J, modes(piece["modes"]))
            require(witness is None,
                    f"{name}[{index}] forbidden harmonic {witness}")
            pieces_checked += 1

    return {"status": "reference-only-verified",
            "normalized_weight_system_verified": True,
            "normalized_actuator_mode_bounds_verified": True,
            "normalized_mode_avoidance_verified": True,
            "azimuth_order": m, "jmax": J,
            "harmonic_count": (2*J+1)**2,
            "actuator_label_count": count, "pieces_checked": pieces_checked,
            "weight_report": report,
            "actual_piece_mapping_verified": False,
            "full_actuator_instance_verified": False,
            "full_certificate_verified": False}


def main(argv):
    try:
        require(len(argv) == 1, "provide exactly one normalized lattice JSON file")
        with Path(argv[0]).open("rb") as f:
            raw = f.read(MAX_BYTES+1)
        require(len(raw) <= MAX_BYTES, "input byte budget exceeded")
        report = verify_actuator(json.loads(raw, object_pairs_hook=unique))
    except (ValueError, ZeroDivisionError, OSError, RecursionError) as exc:
        print(json.dumps({"status": "rejected-or-unresolved", "error": str(exc)}))
        return 2
    print(json.dumps(report, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

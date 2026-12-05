#!/usr/bin/env python3
"""Exact finite-group spherical-harmonic gap verifier for Moana Kernel M1.

This is a research-pack entrypoint, not an enabled M1 runtime action. It
verifies caller-supplied group data only; it never verifies PDE-profile
symmetry, a Navier-Stokes residual, or blow-up.
"""
import argparse
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

from exact_orthogonal_group import (
    invariant_dimensions as matrix_dimensions,
    run as matrix_self_test,
    validate_group,
)
from finite_rotation_class_formulas import (
    cyclic_invariant_dimension,
    dihedral_invariant_dimension,
    polyhedral_invariant_dimension,
    run as class_self_test,
)

INPUT_VERSION = "moana.kernel.symmetry-input.v1"
OUTPUT_VERSION = "moana.kernel.symmetry-result.v1"
GROUP_ID_RE = re.compile(r"^[a-z0-9]+(?:[.-][a-z0-9]+)*$")
MAX_GROUP_ORDER = 256
MAX_DEGREE = 256


def _rational(value, field):
    if type(value) is int:
        return Fraction(value)
    if isinstance(value, str):
        try:
            result = Fraction(value)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"{field} is not a rational") from exc
        if str(result) != value:
            raise ValueError(f"{field} must use reduced canonical rational syntax")
        return result
    raise ValueError(f"{field} must be an integer or canonical rational string")


def _common_fields(data):
    if not isinstance(data, dict):
        raise ValueError("input root must be an object")
    if data.get("schema_version") != INPUT_VERSION:
        raise ValueError("unsupported schema_version")
    group_id = data.get("group_id")
    if not isinstance(group_id, str) or not GROUP_ID_RE.fullmatch(group_id):
        raise ValueError("group_id must be a lowercase identifier")
    max_degree = data.get("max_degree")
    if type(max_degree) is not int or not 1 <= max_degree <= MAX_DEGREE:
        raise ValueError(f"max_degree must be an integer in [1, {MAX_DEGREE}]")
    return group_id, max_degree


def _matrix_input(data, group_id, max_degree):
    if set(data) != {"schema_version", "group_id", "matrices", "max_degree"}:
        raise ValueError("matrix input has unexpected or missing keys")
    raw = data["matrices"]
    if not isinstance(raw, list) or not 1 <= len(raw) <= MAX_GROUP_ORDER:
        raise ValueError("matrices must contain 1..256 group elements")
    matrices = []
    for i, matrix in enumerate(raw):
        if not isinstance(matrix, list) or len(matrix) != 3:
            raise ValueError(f"matrices[{i}] must have three rows")
        rows = []
        for j, row in enumerate(matrix):
            if not isinstance(row, list) or len(row) != 3:
                raise ValueError(f"matrices[{i}][{j}] must have three entries")
            rows.append([
                _rational(value, f"matrices[{i}][{j}][{k}]")
                for k, value in enumerate(row)
            ])
        matrices.append(rows)
    group = validate_group(matrices, max_order=MAX_GROUP_ORDER)
    dimensions = matrix_dimensions(
        group, max_degree=max_degree, max_order=MAX_GROUP_ORDER
    )
    first = next((ell for ell in range(1, len(dimensions))
                  if dimensions[ell] > 0), None)
    if first is None:
        raise ValueError("no invariant harmonic found within max_degree")
    return len(group), dimensions, first, True, "exact-rational-matrix-group"


def _abstract_input(data, group_id, max_degree):
    group_type = data.get("group_type")
    if not isinstance(group_type, str):
        raise ValueError("group_type must be a string")
    if group_type in {"cyclic", "dihedral"}:
        expected = {"schema_version", "group_id", "group_type", "order", "max_degree"}
        if set(data) != expected:
            raise ValueError("cyclic/dihedral input requires exactly the order field")
        order = data["order"]
        minimum = 1 if group_type == "cyclic" else 2
        if type(order) is not int or order < minimum:
            raise ValueError(f"{group_type} order must be an integer >= {minimum}")
        dimensions = tuple(
            cyclic_invariant_dimension(order, ell)
            if group_type == "cyclic"
            else dihedral_invariant_dimension(order, ell)
            for ell in range(max_degree + 1)
        )
        group_order = order if group_type == "cyclic" else 2 * order
    else:
        expected = {"schema_version", "group_id", "group_type", "max_degree"}
        if set(data) != expected:
            raise ValueError("polyhedral input must not contain an order field")
        if group_type not in {"tetrahedral", "octahedral", "icosahedral"}:
            raise ValueError("unknown abstract finite rotation group")
        dimensions = tuple(
            polyhedral_invariant_dimension(group_type, ell)
            for ell in range(max_degree + 1)
        )
        group_order = {
            "tetrahedral": 12,
            "octahedral": 24,
            "icosahedral": 60,
        }[group_type]
    first = next((ell for ell in range(1, len(dimensions))
                  if dimensions[ell] > 0), None)
    if first is None:
        raise ValueError("no invariant harmonic found within max_degree")
    return (
        group_order, dimensions, first, False,
        f"caller-supplied-abstract-{group_type}-group",
    )


def verify_input(data):
    group_id, max_degree = _common_fields(data)
    if "matrices" in data and "group_type" not in data:
        group_order, dimensions, first, matrix_verified, source = _matrix_input(
            data, group_id, max_degree
        )
    elif "group_type" in data and "matrices" not in data:
        group_order, dimensions, first, matrix_verified, source = _abstract_input(
            data, group_id, max_degree
        )
    else:
        raise ValueError("provide exactly one of matrices or group_type")

    coefficient = Fraction(10, 7) + Fraction(40, first * (first + 1))
    return {
        "schema_version": OUTPUT_VERSION,
        "group_id": group_id,
        "group_order": group_order,
        "max_degree": max_degree,
        "invariant_dimensions": list(dimensions),
        "first_invariant_degree": first,
        "quintic_cutoff_coefficient": str(coefficient),
        "matrix_group_exactly_validated": matrix_verified,
        "profile_symmetry_verified": False,
        "calculation_exact": True,
        "representation_source": source,
        "scope": "finite-group harmonic representation only; no PDE profile claim",
        "notes": [
            "Only the supplied finite-group representation calculation is verified.",
            "The caller-supplied group is not verified as a symmetry of any PDE profile.",
            "For DSS profiles, fixed-time angular symmetry requires zero similarity-time shift.",
            "The cutoff coefficient is conditional on the parent DSS localization identity.",
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON input file")
    parser.add_argument(
        "--self-test", action="store_true",
        help="run the exact matrix and conjugacy-class regression suites",
    )
    args = parser.parse_args(argv)
    try:
        if args.self_test:
            matrix_self_test()
            class_self_test()
            print(json.dumps({"status": "self-test-passed"}, sort_keys=True))
            return 0
        if not args.input:
            parser.error("provide an input JSON file or --self-test")
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
        print(json.dumps(verify_input(data), indent=2, sort_keys=True))
        return 0
    except (OSError, json.JSONDecodeError, ValueError, ArithmeticError) as exc:
        print(json.dumps({"status": "invalid-input", "error": str(exc)}),
              file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Exact-rational reference verifier for the global hypotheses in Appendix B.41.

This checks a normalized reference schema only. It does not map unpublished
upstream certificate fields, verify local B.39/B.40 conditions, or establish
a Navier-Stokes theorem.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "b41-global-conditions-reference-v1"


class CertificateError(ValueError):
    """The reference certificate fails a required exact check."""


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise CertificateError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _exact_keys(value: Any, expected: set[str], name: str) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != expected:
        raise CertificateError(f"{name} must contain exactly {sorted(expected)}")
    return value


def _rational(value: Any, name: str) -> Fraction:
    if not isinstance(value, str):
        raise CertificateError(f"{name} must be a canonical rational string")
    try:
        parsed = Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise CertificateError(f"{name} is not a rational") from exc
    if str(parsed) != value:
        raise CertificateError(f"{name} is not canonical: {value!r}")
    return parsed


def _ids(value: Any, name: str) -> list[str]:
    if not isinstance(value, list) or any(
        not isinstance(item, str) or not item for item in value
    ):
        raise CertificateError(f"{name} must be an array of nonempty IDs")
    if len(value) != len(set(value)):
        raise CertificateError(f"{name} contains duplicate IDs")
    return value


def _vector(value: Any, dimension: int, name: str) -> list[Fraction]:
    if not isinstance(value, list) or len(value) != dimension:
        raise CertificateError(f"{name} must have dimension {dimension}")
    return [_rational(item, f"{name}[{i}]") for i, item in enumerate(value)]


def _square_matrix(value: Any, dimension: int, name: str) -> list[list[Fraction]]:
    if not isinstance(value, list) or len(value) != dimension:
        raise CertificateError(f"{name} must be {dimension} by {dimension}")
    return [
        _vector(row, dimension, f"{name}[{i}]")
        for i, row in enumerate(value)
    ]


def _rectangular_matrix(value: Any, rows: int, name: str) -> list[list[Fraction]]:
    if not isinstance(value, list) or len(value) != rows:
        raise CertificateError(f"{name} must have {rows} rows")
    if any(not isinstance(row, list) for row in value):
        raise CertificateError(f"{name} must be rectangular")
    width = len(value[0]) if rows else 0
    if any(len(row) != width for row in value):
        raise CertificateError(f"{name} must be rectangular")
    return [
        [_rational(item, f"{name}[{i}][{j}]") for j, item in enumerate(row)]
        for i, row in enumerate(value)
    ]




def _matrix_rank(matrix: list[list[Fraction]], rows: int, columns: int) -> int:
    """Return exact rational rank by Gauss-Jordan elimination."""
    if len(matrix) != rows or any(len(row) != columns for row in matrix):
        raise CertificateError("internal column matrix has inconsistent dimensions")
    work = [row[:] for row in matrix]
    pivot_row = 0
    for column in range(columns):
        pivot = next(
            (r for r in range(pivot_row, rows) if work[r][column] != 0),
            None,
        )
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        pivot_value = work[pivot_row][column]
        work[pivot_row] = [value / pivot_value for value in work[pivot_row]]
        for r in range(rows):
            if r == pivot_row:
                continue
            factor = work[r][column]
            if factor != 0:
                work[r] = [
                    value - factor * pivot_entry
                    for value, pivot_entry in zip(work[r], work[pivot_row])
                ]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def verify_certificate(data: Any) -> dict[str, Any]:
    top = _exact_keys(
        data,
        {
            "schema_version",
            "root_node_id",
            "slaved_variables",
            "free_variables",
            "nodes",
            "global_columns",
            "root_front",
        },
        "certificate",
    )
    if top["schema_version"] != SCHEMA_VERSION:
        raise CertificateError("unsupported schema_version")

    slaved = _ids(top["slaved_variables"], "slaved_variables")
    free = _ids(top["free_variables"], "free_variables")
    all_variables = slaved + free
    if set(slaved) & set(free):
        raise CertificateError("slaved and free variable IDs must be disjoint")
    variable_set = set(all_variables)
    dimension = len(all_variables)

    nodes = top["nodes"]
    if not isinstance(nodes, list) or not nodes:
        raise CertificateError("nodes must be a nonempty array")
    node_by_id: dict[str, dict[str, Any]] = {}
    expected_columns: dict[tuple[str, str, str], list[Fraction]] = {}
    pivoted: set[str] = set()
    per_node_counts: list[dict[str, Any]] = []

    for index, raw_node in enumerate(nodes):
        node = _exact_keys(
            raw_node,
            {"id", "kind", "pivots", "pivot_slack", "y_columns"},
            f"nodes[{index}]",
        )
        node_id = node["id"]
        if not isinstance(node_id, str) or not node_id:
            raise CertificateError(f"nodes[{index}].id must be nonempty")
        if node_id in node_by_id:
            raise CertificateError(f"duplicate node ID: {node_id}")
        kind = node["kind"]
        if not isinstance(kind, str) or kind not in {"real", "complex"}:
            raise CertificateError(f"nodes[{index}].kind must be real or complex")

        pivots = _ids(node["pivots"], f"nodes[{index}].pivots")
        unknown_pivots = set(pivots) - variable_set
        if unknown_pivots:
            raise CertificateError(
                f"node {node_id} pivots unknown variables: {sorted(unknown_pivots)}"
            )
        slack = node["pivot_slack"]
        if not isinstance(slack, dict) or set(slack) != set(pivots):
            raise CertificateError(
                f"node {node_id} must supply exactly one slack per pivot"
            )
        for variable in pivots:
            if _rational(slack[variable], f"{node_id}.pivot_slack.{variable}") <= 0:
                raise CertificateError(
                    f"node {node_id} has nonpositive pivot slack for {variable}"
                )
        pivoted.update(pivots)

        local_columns = node["y_columns"]
        if not isinstance(local_columns, list):
            raise CertificateError(f"node {node_id}.y_columns must be an array")
        local_ids: set[str] = set()
        for column_index, raw_column in enumerate(local_columns):
            column = _exact_keys(
                raw_column,
                {"id", "vector"},
                f"{node_id}.y_columns[{column_index}]",
            )
            local_id = column["id"]
            if not isinstance(local_id, str) or not local_id or local_id in local_ids:
                raise CertificateError(f"node {node_id} has an invalid/duplicate Y column ID")
            local_ids.add(local_id)
            if kind == "real":
                vector = _vector(
                    column["vector"], dimension, f"{node_id}.{local_id}.vector"
                )
                expected_columns[(node_id, local_id, "real")] = vector
            else:
                complex_vector = _exact_keys(
                    column["vector"],
                    {"real", "imag"},
                    f"{node_id}.{local_id}.vector",
                )
                real_part = _vector(
                    complex_vector["real"], dimension, f"{node_id}.{local_id}.real"
                )
                imag_part = _vector(
                    complex_vector["imag"], dimension, f"{node_id}.{local_id}.imag"
                )
                # The real and imaginary parts are distinct real columns,
                # even when one component happens to be the zero vector.
                expected_columns[(node_id, local_id, "real")] = real_part
                expected_columns[(node_id, local_id, "imag")] = imag_part

        realified_count = len(local_columns) * (1 if kind == "real" else 2)
        per_node_counts.append(
            {"node_id": node_id, "kind": kind, "realified_y_columns": realified_count}
        )
        node_by_id[node_id] = node

    root_node_id = top["root_node_id"]
    if not isinstance(root_node_id, str) or root_node_id not in node_by_id:
        raise CertificateError("root_node_id must identify exactly one node")

    missing_pivots = variable_set - pivoted
    if missing_pivots:
        raise CertificateError(f"global variables never pivoted: {sorted(missing_pivots)}")

    global_columns = top["global_columns"]
    if not isinstance(global_columns, list):
        raise CertificateError("global_columns must be an array")
    actual_columns: dict[tuple[str, str, str], list[Fraction]] = {}
    ordered_vectors: list[list[Fraction]] = []
    global_ids: set[str] = set()
    for index, raw_column in enumerate(global_columns):
        column = _exact_keys(
            raw_column,
            {"id", "node_id", "local_id", "component", "vector"},
            f"global_columns[{index}]",
        )
        global_id = column["id"]
        if not isinstance(global_id, str) or not global_id or global_id in global_ids:
            raise CertificateError("global column IDs must be unique and nonempty")
        global_ids.add(global_id)
        node_id = column["node_id"]
        local_id = column["local_id"]
        component = column["component"]
        if not all(isinstance(item, str) and item for item in (node_id, local_id, component)):
            raise CertificateError("global column node/local/component IDs must be nonempty strings")
        key = (node_id, local_id, component)
        if key in actual_columns:
            raise CertificateError(f"duplicate global column occurrence: {key}")
        if key not in expected_columns:
            raise CertificateError(f"global column is not a realified local Y column: {key}")
        vector = _vector(column["vector"], dimension, f"global_columns[{index}].vector")
        if vector != expected_columns[key]:
            raise CertificateError(f"global column vector disagrees with local Y data: {key}")
        actual_columns[key] = vector
        ordered_vectors.append(vector)

    if set(actual_columns) != set(expected_columns):
        missing = sorted(set(expected_columns) - set(actual_columns))
        extra = sorted(set(actual_columns) - set(expected_columns))
        raise CertificateError(
            f"global/local column bijection failed; missing={missing}, extra={extra}"
        )

    global_column_count = len(global_columns)
    free_variable_count = len(free)
    column_matrix = [
        [ordered_vectors[j][i] for j in range(global_column_count)]
        for i in range(dimension)
    ]
    column_rank = _matrix_rank(column_matrix, dimension, global_column_count)
    paper_count_condition = global_column_count <= free_variable_count
    if column_rank > free_variable_count:
        raise CertificateError(
            f"B.41 rank condition fails: rank {column_rank} "
            f"> {free_variable_count} free variables"
        )
    dimension_bound_method = (
        "paper-column-count"
        if paper_count_condition
        else "exact-rational-rank-generalization"
    )


    root_front = _exact_keys(
        top["root_front"], {"matrix", "gram_factor"}, "root_front"
    )
    root_matrix = _square_matrix(root_front["matrix"], dimension, "root_front.matrix")
    gram = _rectangular_matrix(
        root_front["gram_factor"], dimension, "root_front.gram_factor"
    )
    gram_width = len(gram[0]) if gram else 0
    for i in range(dimension):
        for j in range(dimension):
            gram_entry = sum((gram[i][k] * gram[j][k] for k in range(gram_width)), Fraction(0))
            if gram_entry != root_matrix[i][j]:
                raise CertificateError(
                    f"root_front Gram witness mismatch at ({i}, {j})"
                )

    return {
        "status": "reference-only-verified",
        "upstream_mapping_verified": False,
        "scope_warning": (
            "Checks B.41 global hypotheses in this normalized reference schema only; "
            "does not verify upstream field mapping or local B.39/B.40 conditions."
        ),
        "root_front_psd_verified": True,
        "global_pivot_coverage_verified": True,
        "positive_pivot_slacks_verified": True,
        "global_column_bijection_verified": True,
        "global_column_count_computed": True,
        "paper_column_count_condition_verified": paper_count_condition,
        "rank_based_dimension_condition_verified": True,
        "dimension_bound_method": dimension_bound_method,
        "slaved_variable_count": len(slaved),
        "free_variable_count": free_variable_count,
        "global_variable_count": dimension,
        "pivoted_variable_count": len(pivoted),
        "node_count": len(nodes),
        "global_realified_column_count": global_column_count,
        "global_column_rank": column_rank,
        "column_budget_margin": free_variable_count - column_rank,
        "paper_column_count_margin": free_variable_count - global_column_count,
        "column_count_rule": (
            "paper sufficient condition: count <= free variables; "
            "generalized condition: exact rational rank <= free variables"
        ),
        "per_node_realified_column_counts": per_node_counts,
    }


def example_certificate() -> dict[str, Any]:
    zero_row = ["0", "0", "0", "0", "0"]
    return {
        "schema_version": SCHEMA_VERSION,
        "root_node_id": "root",
        "slaved_variables": ["a0", "a1"],
        "free_variables": ["b0", "b1", "b2"],
        "nodes": [
            {
                "id": "root",
                "kind": "real",
                "pivots": ["a0", "b0"],
                "pivot_slack": {"a0": "1/2", "b0": "1/4"},
                "y_columns": [
                    {"id": "r0", "vector": ["1", "0", "0", "0", "0"]}
                ],
            },
            {
                "id": "child",
                "kind": "complex",
                "pivots": ["a1", "b1", "b2"],
                "pivot_slack": {"a1": "1", "b1": "2", "b2": "3"},
                "y_columns": [
                    {
                        "id": "c0",
                        "vector": {
                            "real": ["0", "1", "0", "0", "0"],
                            "imag": ["0", "0", "1", "0", "0"],
                        },
                    }
                ],
            },
        ],
        "global_columns": [
            {
                "id": "root:r0:real",
                "node_id": "root",
                "local_id": "r0",
                "component": "real",
                "vector": ["1", "0", "0", "0", "0"],
            },
            {
                "id": "child:c0:real",
                "node_id": "child",
                "local_id": "c0",
                "component": "real",
                "vector": ["0", "1", "0", "0", "0"],
            },
            {
                "id": "child:c0:imag",
                "node_id": "child",
                "local_id": "c0",
                "component": "imag",
                "vector": ["0", "0", "1", "0", "0"],
            },
        ],
        "root_front": {
            "matrix": [zero_row[:] for _ in range(5)],
            "gram_factor": [[], [], [], [], []],
        },
    }


def _load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as stream:
        return json.load(stream, object_pairs_hook=_unique_object)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)
    if args.self_test:
        data = example_certificate()
    elif args.certificate is not None:
        try:
            data = _load_json(args.certificate)
        except (OSError, json.JSONDecodeError, CertificateError) as exc:
            print(json.dumps({"status": "rejected", "error": str(exc)}, indent=2))
            return 2
    else:
        parser.error("provide a certificate JSON path or --self-test")
    try:
        report = verify_certificate(data)
    except CertificateError as exc:
        print(json.dumps({"status": "rejected", "error": str(exc)}, indent=2))
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

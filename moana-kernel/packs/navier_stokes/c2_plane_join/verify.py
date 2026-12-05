#!/usr/bin/env python3
"""Exact-rational reference checker for C2 jets across a plane interface.

The normalized schema records one-sided endpoint jets. It is not an upstream
certificate parser and does not verify regularity away from the interface.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "c2-plane-join-reference-v1"


class JoinCertificateError(ValueError):
    """The reference C2 join data fail an exact check."""


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise JoinCertificateError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _exact_keys(value: Any, expected: set[str], name: str) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != expected:
        raise JoinCertificateError(f"{name} must contain exactly {sorted(expected)}")
    return value


def _rational(value: Any, name: str) -> Fraction:
    if not isinstance(value, str):
        raise JoinCertificateError(f"{name} must be a canonical rational string")
    try:
        parsed = Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise JoinCertificateError(f"{name} is not rational") from exc
    if str(parsed) != value:
        raise JoinCertificateError(f"{name} is not canonical: {value!r}")
    return parsed


def _jet(value: Any, name: str) -> list[Fraction]:
    if not isinstance(value, list) or len(value) != 3:
        raise JoinCertificateError(f"{name} must contain [f(0), f'(0), f''(0)]")
    return [_rational(item, f"{name}[{i}]") for i, item in enumerate(value)]


def verify_certificate(data: Any) -> dict[str, Any]:
    top = _exact_keys(data, {"schema_version", "join_order", "functions"}, "certificate")
    if top["schema_version"] != SCHEMA_VERSION:
        raise JoinCertificateError("unsupported schema_version")
    if type(top["join_order"]) is not int or top["join_order"] != 2:
        raise JoinCertificateError("only C2 joins (join_order=2) are supported")
    functions = top["functions"]
    if not isinstance(functions, list) or not functions:
        raise JoinCertificateError("functions must be a nonempty array")

    seen_names: set[str] = set()
    reports: list[dict[str, Any]] = []
    for index, raw in enumerate(functions):
        item = _exact_keys(
            raw,
            {"name", "left_coordinate", "left_jet", "right_jet"},
            f"functions[{index}]",
        )
        name = item["name"]
        if not isinstance(name, str) or not name or name in seen_names:
            raise JoinCertificateError("function names must be unique nonempty strings")
        seen_names.add(name)
        coordinate = item["left_coordinate"]
        if not isinstance(coordinate, str) or coordinate not in {"global_eta", "reflected_s"}:
            raise JoinCertificateError(
                f"{name}.left_coordinate must be global_eta or reflected_s"
            )
        left = _jet(item["left_jet"], f"{name}.left_jet")
        right = _jet(item["right_jet"], f"{name}.right_jet")
        # If the left branch is parameterized by s=-eta, odd derivatives
        # change sign when converted back to the global eta coordinate.
        left_global = [left[0], -left[1] if coordinate == "reflected_s" else left[1], left[2]]
        for order, (left_value, right_value) in enumerate(zip(left_global, right)):
            if left_value != right_value:
                raise JoinCertificateError(
                    f"{name} fails C2 join at derivative order {order}: "
                    f"left={left_value}, right={right_value}"
                )
        reports.append(
            {
                "name": name,
                "left_coordinate": coordinate,
                "left_global_eta_jet": [str(value) for value in left_global],
                "right_global_eta_jet": [str(value) for value in right],
                "joined_through_order": 2,
            }
        )

    return {
        "status": "reference-only-verified",
        "upstream_mapping_verified": False,
        "scope_warning": (
            "Checks exact one-sided endpoint jets in this normalized reference schema; "
            "does not verify upstream field mapping or C2 regularity away from the interface."
        ),
        "join_order": 2,
        "function_count": len(reports),
        "functions": reports,
    }


def example_certificate() -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "join_order": 2,
        "functions": [
            {
                "name": "D_0",
                "left_coordinate": "global_eta",
                "left_jet": ["1", "2", "3"],
                "right_jet": ["1", "2", "3"],
            },
            {
                "name": "Z_0",
                "left_coordinate": "reflected_s",
                "left_jet": ["2", "-1", "5"],
                "right_jet": ["2", "1", "5"],
            },
        ],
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
        except (OSError, json.JSONDecodeError, JoinCertificateError) as exc:
            print(json.dumps({"status": "rejected", "error": str(exc)}, indent=2))
            return 2
    else:
        parser.error("provide a certificate JSON path or --self-test")
    try:
        report = verify_certificate(data)
    except JoinCertificateError as exc:
        print(json.dumps({"status": "rejected", "error": str(exc)}, indent=2))
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Fail-closed bridge from an Appendix B JSON certificate to the exact V-matrix checker.

The legacy V_invertible Boolean is metadata only. A positive result requires
the actual square V_matrix interval enclosure and an exact Neumann bound < 1.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

from interval_matrix_nonsingularity import certify_nonsingular

SCHEMA_VERSION = "appendix-b-v-matrix-receipt.v1"


def _entry(value: Any) -> Any:
    """Normalize a scalar or closed interval without introducing floats."""
    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError("V_matrix entries must use exact integers or rational strings")
    if isinstance(value, str):
        text = value.strip()
        if text.startswith("[") or text.endswith("]"):
            if not (text.startswith("[") and text.endswith("]")):
                raise ValueError("malformed bracket interval")
            endpoints = text[1:-1].split(",")
            if len(endpoints) != 2:
                raise ValueError("bracket interval must contain exactly two endpoints")
            return endpoints[0].strip(), endpoints[1].strip()
        return text
    if isinstance(value, list):
        if len(value) != 2:
            raise ValueError("array interval must contain exactly two endpoints")
        return value
    if isinstance(value, int):
        return value
    raise TypeError(f"unsupported V_matrix entry type: {type(value).__name__}")


def _fraction_matrix(matrix: Any) -> list[list[str]]:
    return [[str(value) for value in row] for row in matrix]


def _residual_matrix(matrix: Any) -> list[list[list[str]]]:
    return [[[str(lo), str(hi)] for lo, hi in row] for row in matrix]


def verify_certificate_object(
    certificate: Any, certificate_sha256: str | None = None
) -> dict[str, Any]:
    """Verify V from supplied interval data; never trust V_invertible alone."""
    receipt: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "status": "inconclusive",
        "evidence": "none",
        "certificate_sha256": certificate_sha256,
        "matrix_order": None,
        "q": None,
        "preconditioner": None,
        "residual": None,
        "reason": "",
    }
    if not isinstance(certificate, dict):
        receipt.update(status="invalid", reason="certificate root must be a JSON object")
        return receipt

    legacy_flag = certificate.get("V_invertible")
    if "V_invertible" in certificate and not isinstance(legacy_flag, bool):
        receipt.update(status="invalid", reason="V_invertible, when present, must be Boolean")
        return receipt
    if legacy_flag is False:
        receipt.update(
            reason="legacy V_invertible flag is false; no positive invertibility claim accepted"
        )
        return receipt

    raw = certificate.get("V_matrix")
    if raw is None:
        receipt.update(
            reason="V_matrix is missing; V_invertible is an input assertion, not evidence"
        )
        return receipt
    if not isinstance(raw, list) or not raw:
        receipt.update(status="invalid", reason="V_matrix must be a nonempty square array")
        return receipt

    order = len(raw)
    receipt["matrix_order"] = order
    d_j = certificate.get("d_j")
    if not isinstance(d_j, list) or len(d_j) != order:
        receipt.update(
            status="invalid",
            reason="V_matrix order must equal the number of d_j coefficients",
        )
        return receipt

    try:
        matrix = []
        for row in raw:
            if not isinstance(row, list) or len(row) != order:
                raise ValueError("V_matrix must be square")
            matrix.append([_entry(value) for value in row])
        result = certify_nonsingular(matrix)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        receipt.update(status="invalid", reason=f"invalid V_matrix: {exc}")
        return receipt

    receipt["q"] = None if result["q"] is None else str(result["q"])
    if result.get("preconditioner") is not None:
        receipt["preconditioner"] = _fraction_matrix(result["preconditioner"])
    if result.get("residual") is not None:
        receipt["residual"] = _residual_matrix(result["residual"])
    receipt["reason"] = result["reason"]
    if result["status"] == "certified":
        receipt.update(
            status="certified",
            evidence="exact-rational interval Neumann-series bound",
        )
    else:
        receipt.update(
            status="inconclusive",
            evidence="exact-rational interval test did not certify",
        )
    return receipt


def verify_certificate_file(path: str | Path) -> dict[str, Any]:
    """Load a JSON certificate and bind the receipt to its exact file bytes."""
    source = Path(path).read_bytes()
    digest = hashlib.sha256(source).hexdigest()
    try:
        certificate = json.loads(source)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        return {
            "schema_version": SCHEMA_VERSION,
            "status": "invalid",
            "evidence": "none",
            "certificate_sha256": digest,
            "matrix_order": None,
            "q": None,
            "preconditioner": None,
            "residual": None,
            "reason": f"certificate is not valid UTF-8 JSON: {exc}",
        }
    return verify_certificate_object(certificate, digest)
def _proof_matrix(matrix: list[list[Any]]) -> list[list[str]]:
    """Serialize interval pairs in the string format consumed by Arb/FLINT."""
    normalized = []
    for row in matrix:
        normalized_row = []
        for value in row:
            parsed = _entry(value)
            if isinstance(parsed, (list, tuple)):
                normalized_row.append(f"[{parsed[0]}, {parsed[1]}]")
            else:
                normalized_row.append(str(parsed))
        normalized.append(normalized_row)
    return normalized


def prepare_companion_proof(
    certificate_path: str | Path, matrix_path: str | Path | None = None
) -> tuple[dict[str, Any], bytes | None]:
    """Build a separate proof file without changing the published certificate."""
    certificate_bytes = Path(certificate_path).read_bytes()
    certificate_sha256 = hashlib.sha256(certificate_bytes).hexdigest()
    certificate = json.loads(certificate_bytes)

    if matrix_path is None:
        matrix_bytes = certificate_bytes
        matrix_data = certificate
    else:
        matrix_bytes = Path(matrix_path).read_bytes()
        matrix_data = json.loads(matrix_bytes)

    if not isinstance(certificate, dict) or not isinstance(matrix_data, dict):
        raise ValueError("certificate and matrix input must be JSON objects")
    if "V_matrix" not in matrix_data:
        raise ValueError("matrix input is missing V_matrix")
    if matrix_path is not None and matrix_data.get("d_j") != certificate.get("d_j"):
        raise ValueError("matrix input d_j must exactly match the source certificate d_j")

    candidate = dict(certificate)
    candidate["V_matrix"] = matrix_data["V_matrix"]
    receipt = verify_certificate_object(candidate, certificate_sha256)
    if receipt["status"] != "certified":
        return receipt, None

    proof = {
        "schema_version": "appendix-b-v-matrix-proof.v1",
        "source_certificate_sha256": certificate_sha256,
        "V_matrix": _proof_matrix(matrix_data["V_matrix"]),
        "V_preconditioner": receipt["preconditioner"],
    }
    proof_bytes = (json.dumps(proof, indent=2, sort_keys=True) + "\n").encode("utf-8")
    receipt["matrix_input_sha256"] = hashlib.sha256(matrix_bytes).hexdigest()
    receipt["proof_sha256"] = hashlib.sha256(proof_bytes).hexdigest()
    return receipt, proof_bytes


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Fail-closed exact-rational preparation of Appendix B V-matrix proof"
    )
    parser.add_argument("certificate", help="original Appendix B certificate JSON")
    parser.add_argument("--matrix-input", help="JSON containing V_matrix and matching d_j")
    parser.add_argument("--proof-output", help="write a SHA-256-bound companion proof JSON")
    parser.add_argument("--output", help="write the JSON verification receipt to this path")
    args = parser.parse_args()
    try:
        if args.matrix_input or args.proof_output:
            receipt, proof_bytes = prepare_companion_proof(
                args.certificate, args.matrix_input
            )
            if args.proof_output and proof_bytes is not None:
                Path(args.proof_output).write_bytes(proof_bytes)
            elif args.proof_output:
                print("No companion proof written: V_matrix was not certified.", file=sys.stderr)
        else:
            receipt = verify_certificate_file(args.certificate)
    except (OSError, ValueError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        receipt = {
            "schema_version": SCHEMA_VERSION,
            "status": "invalid",
            "evidence": "none",
            "certificate_sha256": None,
            "matrix_order": None,
            "q": None,
            "preconditioner": None,
            "residual": None,
            "reason": f"cannot prepare V-matrix proof: {exc}",
        }
    rendered = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return {"certified": 0, "inconclusive": 2, "invalid": 3}[receipt["status"]]


if __name__ == "__main__":
    raise SystemExit(main())

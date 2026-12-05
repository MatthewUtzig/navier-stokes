#!/usr/bin/env python3
"""Exact-rational interval Neumann certificate for square-matrix invertibility.

The checker proves a conditional statement about the supplied interval box.
It does not validate how that box was obtained or map it to a paper theorem.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

CERTIFICATE_ID = "ns.interval-matrix-neumann-invertibility.v1"
SCHEMA_VERSION = "moana.kernel.certificate.v1"
RESULT_SCHEMA_VERSION = "moana.kernel.certificate-result.v1"
HASH_RE = re.compile(r"^[a-f0-9]{64}$")
MAX_DIMENSION = 32
MAX_RATIONAL_CHARS = 128
MAX_INPUT_BYTES = 64 * 1024


def _strict_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_constant(value: str) -> None:
    raise ValueError(f"non-standard JSON numeric token is forbidden: {value}")


def parse_certificate_bytes(raw: bytes) -> Any:
    if len(raw) > MAX_INPUT_BYTES:
        raise ValueError("certificate input exceeds the 64 KiB limit")
    try:
        return json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_strict_object,
            parse_constant=_reject_constant,
        )
    except UnicodeDecodeError as exc:
        raise ValueError("certificate must be UTF-8 JSON") from exc


def load_certificate(path: str | Path) -> Any:
    return parse_certificate_bytes(Path(path).read_bytes())


def parse_rational(value: Any, field: str) -> Fraction:
    if not isinstance(value, str) or not value or len(value) > MAX_RATIONAL_CHARS:
        raise ValueError(f"{field} must be a bounded canonical rational string")
    try:
        result = Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{field} is not a valid rational") from exc
    if str(result) != value:
        raise ValueError(f"{field} must use reduced canonical rational syntax")
    return result


class Interval:
    """Closed rational interval with exact outward arithmetic."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo: Fraction, hi: Fraction | None = None) -> None:
        self.lo = Fraction(lo)
        self.hi = self.lo if hi is None else Fraction(hi)
        if self.lo > self.hi:
            raise ValueError("interval lower endpoint exceeds upper endpoint")

    def __add__(self, other: "Interval") -> "Interval":
        return Interval(self.lo + other.lo, self.hi + other.hi)

    def __neg__(self) -> "Interval":
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other: "Interval") -> "Interval":
        return self + (-other)

    def scale(self, scalar: Fraction) -> "Interval":
        scalar = Fraction(scalar)
        if scalar >= 0:
            return Interval(self.lo * scalar, self.hi * scalar)
        return Interval(self.hi * scalar, self.lo * scalar)

    def abs_upper(self) -> Fraction:
        return max(abs(self.lo), abs(self.hi))

    def contains_zero(self) -> bool:
        """Whether zero belongs to this closed interval."""
        return self.lo <= 0 <= self.hi

    def excludes_zero(self) -> bool:
        """A proof-grade nonzero predicate; touching zero is not exclusion."""
        return self.hi < 0 or self.lo > 0

    def is_singleton(self) -> bool:
        return self.lo == self.hi

    def is_exactly(self, value: Fraction) -> bool:
        """Prove equality to a rational only for an exact point interval."""
        value = Fraction(value)
        return self.lo == self.hi == value

    def equals_exact_singleton(self, other: "Interval") -> bool:
        """Prove value equality only when both enclosures are the same point."""
        if not isinstance(other, Interval):
            raise TypeError("exact interval equality requires another Interval")
        return self.is_singleton() and other.is_singleton() and self.lo == other.lo

    def definitely_less_than(self, other: "Interval") -> bool:
        """Prove x < y for every x in self and y in other."""
        if not isinstance(other, Interval):
            raise TypeError("interval ordering requires another Interval")
        return self.hi < other.lo

    def definitely_disjoint(self, other: "Interval") -> bool:
        """Prove two closed intervals have no common point."""
        if not isinstance(other, Interval):
            raise TypeError("interval disjointness requires another Interval")
        return self.hi < other.lo or other.hi < self.lo

    def definitely_leq(self, other: "Interval") -> bool:
        """Prove x <= y for every x in self and y in other."""
        if not isinstance(other, Interval):
            raise TypeError("interval ordering requires another Interval")
        return self.hi <= other.lo

    def multiply(self, other: "Interval") -> "Interval":
        """Exact closed-interval product; Fraction comparisons are decidable."""
        if not isinstance(other, Interval):
            raise TypeError("interval multiplication requires another Interval")
        products = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return Interval(min(products), max(products))


def _exact_keys(value: Any, expected: set[str], field: str) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != expected:
        raise ValueError(f"{field} must contain exactly {sorted(expected)}")
    return value


def _parse_interval_matrix(raw: Any, n: int) -> list[list[Interval]]:
    if not isinstance(raw, list) or len(raw) != n:
        raise ValueError("matrix_interval must have exactly dimension rows")
    matrix: list[list[Interval]] = []
    for i, row in enumerate(raw):
        if not isinstance(row, list) or len(row) != n:
            raise ValueError(f"matrix_interval row {i} must have dimension entries")
        parsed_row: list[Interval] = []
        for j, cell in enumerate(row):
            cell = _exact_keys(cell, {"lower", "upper"}, f"matrix_interval[{i}][{j}]")
            lo = parse_rational(cell["lower"], f"matrix_interval[{i}][{j}].lower")
            hi = parse_rational(cell["upper"], f"matrix_interval[{i}][{j}].upper")
            parsed_row.append(Interval(lo, hi))
        matrix.append(parsed_row)
    return matrix


def _parse_rational_matrix(raw: Any, n: int) -> list[list[Fraction]]:
    if not isinstance(raw, list) or len(raw) != n:
        raise ValueError("approx_inverse must have exactly dimension rows")
    matrix: list[list[Fraction]] = []
    for i, row in enumerate(raw):
        if not isinstance(row, list) or len(row) != n:
            raise ValueError(f"approx_inverse row {i} must have dimension entries")
        matrix.append([
            parse_rational(value, f"approx_inverse[{i}][{j}]")
            for j, value in enumerate(row)
        ])
    return matrix


def interval_matrix_product(
    left: list[list[Interval]],
    right: list[list[Fraction]],
) -> list[list[Interval]]:
    n = len(left)
    product: list[list[Interval]] = []
    for i in range(n):
        row: list[Interval] = []
        for j in range(n):
            total = Interval(Fraction(0))
            for k in range(n):
                total = total + left[i][k].scale(right[k][j])
            row.append(total)
        product.append(row)
    return product


def rational_interval_matrix_product(
    left: list[list[Fraction]],
    right: list[list[Interval]],
) -> list[list[Interval]]:
    """Multiply a rational matrix on the left of an interval matrix."""
    n = len(left)
    product: list[list[Interval]] = []
    for i in range(n):
        row: list[Interval] = []
        for j in range(n):
            total = Interval(Fraction(0))
            for k in range(n):
                total = total + right[k][j].scale(left[i][k])
            row.append(total)
        product.append(row)
    return product


def identity_minus(matrix: list[list[Interval]]) -> list[list[Interval]]:
    n = len(matrix)
    return [
        [Interval(Fraction(int(i == j))) - matrix[i][j] for j in range(n)]
        for i in range(n)
    ]


def interval_norm_inf_upper(matrix: list[list[Interval]]) -> Fraction:
    return max(sum(entry.abs_upper() for entry in row) for row in matrix)


def rational_norm_inf(matrix: list[list[Fraction]]) -> Fraction:
    return max(sum(abs(entry) for entry in row) for row in matrix)


def _canonical_input_sha256(data: dict[str, Any]) -> str:
    canonical = json.dumps(
        data, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def validate_certificate(data: Any) -> dict[str, Any]:
    expected = {
        "schema_version", "certificate_id", "domain_id", "matrix_id",
        "dimension", "matrix_interval", "approx_inverse", "evidence",
        "example_only",
    }
    data = _exact_keys(data, expected, "certificate")
    if data["schema_version"] != SCHEMA_VERSION:
        raise ValueError("unsupported schema_version")
    if data["certificate_id"] != CERTIFICATE_ID:
        raise ValueError("unsupported certificate_id")
    if data["domain_id"] != "pde.navier-stokes":
        raise ValueError("unsupported domain_id")
    matrix_id = data["matrix_id"]
    if not isinstance(matrix_id, str) or not matrix_id.strip() or len(matrix_id) > 128:
        raise ValueError("matrix_id must be a nonempty string of at most 128 characters")

    n = data["dimension"]
    if type(n) is not int or not 1 <= n <= MAX_DIMENSION:
        raise ValueError(f"dimension must be an integer in [1, {MAX_DIMENSION}]")
    if type(data["example_only"]) is not bool:
        raise ValueError("example_only must be boolean")

    evidence = _exact_keys(
        data["evidence"],
        {"matrix_enclosure_sha256", "approx_inverse_sha256", "bound_method", "precision_bits"},
        "evidence",
    )
    for key in ("matrix_enclosure_sha256", "approx_inverse_sha256"):
        if not isinstance(evidence[key], str) or not HASH_RE.fullmatch(evidence[key]):
            raise ValueError(f"evidence.{key} must be 64 lowercase hexadecimal characters")
    method = evidence["bound_method"]
    if not isinstance(method, str) or method not in {"exact-rational", "arb-interval", "flint-interval", "synthetic-example"}:
        raise ValueError("unsupported evidence.bound_method")
    precision = evidence["precision_bits"]
    if type(precision) is not int or precision < 0:
        raise ValueError("evidence.precision_bits must be a nonnegative integer")
    if method in {"exact-rational", "synthetic-example"} and precision != 0:
        raise ValueError(f"{method} requires precision_bits=0")
    if method in {"arb-interval", "flint-interval"} and precision < 1:
        raise ValueError("interval-library methods require positive precision_bits")
    if data["example_only"] and method != "synthetic-example":
        raise ValueError("example_only certificates must use synthetic-example method")
    if not data["example_only"] and method == "synthetic-example":
        raise ValueError("non-example certificates cannot use synthetic-example method")

    return {
        "matrix_id": matrix_id,
        "dimension": n,
        "matrix": _parse_interval_matrix(data["matrix_interval"], n),
        "approx_inverse": _parse_rational_matrix(data["approx_inverse"], n),
        "evidence": evidence,
        "example_only": data["example_only"],
    }


def verify_certificate(data: Any) -> dict[str, Any]:
    parsed = validate_certificate(data)
    matrix = parsed["matrix"]
    approximate_inverse = parsed["approx_inverse"]

    # A square approximate inverse can be checked from either side. The two
    # induced infinity-norm residual bounds need not be equal for nonnormal
    # matrices, so checking both can certify cases where one side is weak.
    right_residual = identity_minus(
        interval_matrix_product(matrix, approximate_inverse)
    )
    left_residual = identity_minus(
        rational_interval_matrix_product(approximate_inverse, matrix)
    )
    right_q = interval_norm_inf_upper(right_residual)
    left_q = interval_norm_inf_upper(left_residual)
    inverse_approx_norm = rational_norm_inf(approximate_inverse)

    right_bound = inverse_approx_norm / (1 - right_q) if right_q < 1 else None
    left_bound = inverse_approx_norm / (1 - left_q) if left_q < 1 else None
    candidates: list[tuple[Fraction, str, Fraction]] = []
    if right_bound is not None:
        candidates.append((right_bound, "right", right_q))
    if left_bound is not None:
        candidates.append((left_bound, "left", left_q))

    example_only = parsed["example_only"]
    if candidates:
        selected_bound, selected_orientation, selected_q = min(
            candidates, key=lambda candidate: candidate[0]
        )
        status = "example-only-invertible" if example_only else "conditional-invertibility-certified"
        inverse_bound: str | None = str(selected_bound)
        proof_statement = (
            "Every real matrix in the supplied interval box is invertible. "
            f"The {selected_orientation}-preconditioned Neumann residual has norm "
            f"at most {selected_q}, giving the reported inverse-norm bound."
        )
        contraction_margin: str | None = str(1 - selected_q)
    else:
        selected_q = min(right_q, left_q)
        selected_orientation = "none"
        status = "inconclusive"
        inverse_bound = None
        contraction_margin = None
        proof_statement = (
            "Neither I - V B nor I - B V has a certified infinity-norm bound below one. "
            "This is inconclusive and does not imply that any matrix in the interval box is singular."
        )

    return {
        "schema_version": RESULT_SCHEMA_VERSION,
        "certificate_id": CERTIFICATE_ID,
        "matrix_id": parsed["matrix_id"],
        "dimension": parsed["dimension"],
        "status": status,
        "neumann_residual_norm_inf_upper": str(selected_q),
        "right_residual_norm_inf_upper": str(right_q),
        "left_residual_norm_inf_upper": str(left_q),
        "right_inverse_norm_inf_upper": str(right_bound) if right_bound is not None else None,
        "left_inverse_norm_inf_upper": str(left_bound) if left_bound is not None else None,
        "selected_orientation": selected_orientation,
        "contraction_margin_lower": contraction_margin,
        "approx_inverse_norm_inf": str(inverse_approx_norm),
        "inverse_norm_inf_upper": inverse_bound,
        "example_only": example_only,
        "proof_statement": proof_statement,
        "canonical_input_sha256": _canonical_input_sha256(data),
        "input_bounds_independently_validated": False,
        "evidence_hashes_rehashed": False,
        "notes": [
            "The result is conditional on matrix_interval enclosing the intended real matrix.",
            "Both I - V B (right) and I - B V (left) are checked; the tightest certified inverse bound is selected.",
            "The source of the enclosure and its mapping to any paper/Lean field are not verified.",
            "Evidence hashes are syntax-checked only and are not rehashed.",
            "If both residual bounds are at least one, the result is inconclusive, not a singularity certificate.",
        ],
    }


def example_certificate() -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "certificate_id": CERTIFICATE_ID,
        "domain_id": "pde.navier-stokes",
        "matrix_id": "synthetic-2x2-example",
        "dimension": 2,
        "matrix_interval": [
            [
                {"lower": "1999/1000", "upper": "2001/1000"},
                {"lower": "999/1000", "upper": "1001/1000"},
            ],
            [
                {"lower": "999/1000", "upper": "1001/1000"},
                {"lower": "999/1000", "upper": "1001/1000"},
            ],
        ],
        "approx_inverse": [["1", "-1"], ["-1", "2"]],
        "evidence": {
            "matrix_enclosure_sha256": "0" * 64,
            "approx_inverse_sha256": "1" * 64,
            "bound_method": "synthetic-example",
            "precision_bits": 0,
        },
        "example_only": True,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?", help="certificate JSON file")
    parser.add_argument("--self-test", action="store_true",
                        help="verify a synthetic 2x2 example only")
    args = parser.parse_args(argv)
    try:
        data = example_certificate() if args.self_test else (
            load_certificate(args.certificate) if args.certificate else None
        )
        if data is None:
            parser.error("provide a certificate path or --self-test")
        report = verify_certificate(data)
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0 if report["status"] != "inconclusive" else 1
    except (OSError, ValueError, ArithmeticError) as exc:
        print(json.dumps({"status": "invalid-certificate", "error": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

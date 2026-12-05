#!/usr/bin/env python3
"""Fail-closed validator for the disabled X48 + four-X24 Moana policy template."""
from __future__ import annotations

import argparse
import ipaddress
import json
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any

EXPECTED_WORKERS = frozenset({"x24-01", "x24-02", "x24-03", "x24-04"})
MACHINE_ID_RE = re.compile(r"^[0-9a-f]{32}$")
INSTANCE_ID_RE = re.compile(r"^i-[0-9a-f]{8,17}$")

TOP_LEVEL_KEYS = frozenset({
    "schema_version", "coordinator_id", "policy_role", "worker_roster_version",
    "coordinator_machine_id", "coordinator_az", "coordinator_private_address",
    "vpc_only", "require_mtls", "require_signed_worker_receipts",
    "require_fenced_leases", "same_az_only", "max_worker_clock_skew_seconds",
    "workers", "capacity", "admission", "per_job_limits", "allowed_scratch_roots",
})
WORKER_KEYS = frozenset({
    "machine_id", "instance_id", "private_address", "availability_zone",
    "worker_class", "enabled", "scratch_root", "max_cpu_slots",
    "max_memory_gib", "max_io_slots", "max_gpu_slots", "tags",
    "requires_vpc_only", "requires_mtls", "requires_signed_receipts",
    "requires_fenced_lease",
})
CAPACITY_KEYS = frozenset({
    "mode", "global_active_job_cap", "per_worker_active_job_cap",
    "min_jobs_per_host", "cpu_slot_basis", "cpu_overcommit",
    "memory_headroom_gib", "io_overcommit", "gpu_overcommit",
    "cpu_memory_weight", "cpu_io_weight", "cpu_gpu_weight",
})
ADMISSION_KEYS = frozenset({
    "max_load_per_cpu", "max_cpu_psi_percent", "max_io_psi_percent",
    "max_root_used_percent", "min_memory_available_gib",
    "min_scratch_available_gib", "max_telemetry_age_seconds",
    "require_psi", "require_fresh_metrics", "require_same_az",
    "require_vpc_only", "require_mtls", "require_signed_receipts",
    "require_fenced_leases", "require_clean_d_state", "require_no_oom_recent",
    "require_no_swap_pressure",
})
JOB_LIMIT_KEYS = frozenset({
    "cpu_slots", "memory_gib", "io_slots", "gpu_slots",
    "wallclock_seconds", "max_retries", "priority", "network_access",
})


def _private_ip(value: Any, label: str, errors: list[str]) -> None:
    if not isinstance(value, str):
        errors.append(f"{label} must be a string IP address")
        return
    try:
        address = ipaddress.ip_address(value)
    except ValueError:
        errors.append(f"{label} is not a valid IP address")
        return
    if not address.is_private or address.is_loopback or address.is_link_local:
        errors.append(f"{label} must be a private VPC address")


def _exact_keys(value: Any, expected: frozenset[str], label: str, errors: list[str]) -> bool:
    if not isinstance(value, dict):
        errors.append(f"{label} must be an object")
        return False
    actual = set(value)
    if actual != expected:
        missing = sorted(expected - actual)
        extra = sorted(actual - expected)
        errors.append(f"{label} keys mismatch; missing={missing}, extra={extra}")
        return False
    return True


def _number(value: Any, label: str, errors: list[str]) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        errors.append(f"{label} must be numeric")
        return None
    return float(value)


def validate_x48_hub_four_x24_policy(policy: Any) -> list[str]:
    errors: list[str] = []
    if not _exact_keys(policy, TOP_LEVEL_KEYS, "policy", errors):
        return errors

    if policy["schema_version"] != "moana.federation.policy.v2":
        errors.append("schema_version must be moana.federation.policy.v2")
    if policy["coordinator_id"] != "x48" or policy["policy_role"] != "hub":
        errors.append("X48 must be the coordinator and policy role must be hub")
    if policy["worker_roster_version"] != "v93":
        errors.append("worker_roster_version must be v93")
    if not isinstance(policy["coordinator_machine_id"], str) or not MACHINE_ID_RE.fullmatch(policy["coordinator_machine_id"]):
        errors.append("coordinator_machine_id must be 32 lowercase hexadecimal characters")
    if not isinstance(policy["coordinator_az"], str) or not policy["coordinator_az"]:
        errors.append("coordinator_az must be non-empty")
    _private_ip(policy["coordinator_private_address"], "coordinator_private_address", errors)

    for key in ("vpc_only", "require_mtls", "require_signed_worker_receipts",
                "require_fenced_leases", "same_az_only"):
        if policy[key] is not True:
            errors.append(f"{key} must be true")
    skew = _number(policy["max_worker_clock_skew_seconds"], "max_worker_clock_skew_seconds", errors)
    if skew is not None and not 0 <= skew <= 30:
        errors.append("max_worker_clock_skew_seconds must be between 0 and 30")

    roots = policy["allowed_scratch_roots"]
    if not isinstance(roots, list) or not roots or any(
        not isinstance(path, str) or not path.startswith("/") or "\\\\" in path
        or "\x00" in path or ".." in PurePosixPath(path).parts
        or str(PurePosixPath(path)) != path
        for path in roots
    ):
        errors.append("allowed_scratch_roots must be a non-empty list of safe absolute paths")
        roots = []
    if len(set(roots)) != len(roots):
        errors.append("allowed_scratch_roots must not contain duplicates")

    capacity = policy["capacity"]
    if _exact_keys(capacity, CAPACITY_KEYS, "capacity", errors):
        exact_capacity = {
            "mode": "available_cpu",
            "global_active_job_cap": 2,
            "per_worker_active_job_cap": 1,
            "min_jobs_per_host": 1,
            "cpu_slot_basis": "affinity",
            "cpu_overcommit": 1,
            "memory_headroom_gib": 4,
            "io_overcommit": 1,
            "gpu_overcommit": 1,
        }
        for key, expected in exact_capacity.items():
            if capacity[key] != expected:
                errors.append(f"capacity.{key} must equal {expected!r}")
        for key in ("cpu_memory_weight", "cpu_io_weight", "cpu_gpu_weight"):
            value = _number(capacity[key], f"capacity.{key}", errors)
            if value is not None and not 0 <= value <= 1:
                errors.append(f"capacity.{key} must be between 0 and 1")

    admission = policy["admission"]
    if _exact_keys(admission, ADMISSION_KEYS, "admission", errors):
        maximums = {
            "max_load_per_cpu": 0.5,
            "max_cpu_psi_percent": 5,
            "max_io_psi_percent": 5,
            "max_root_used_percent": 85,
            "max_telemetry_age_seconds": 15,
        }
        minimums = {
            "min_memory_available_gib": 32,
            "min_scratch_available_gib": 128,
        }
        for key, ceiling in maximums.items():
            value = _number(admission[key], f"admission.{key}", errors)
            if value is not None and value > ceiling:
                errors.append(f"admission.{key} must be <= {ceiling}")
        for key, floor in minimums.items():
            value = _number(admission[key], f"admission.{key}", errors)
            if value is not None and value < floor:
                errors.append(f"admission.{key} must be >= {floor}")
        for key in (
            "require_psi", "require_fresh_metrics", "require_same_az",
            "require_vpc_only", "require_mtls", "require_signed_receipts",
            "require_fenced_leases", "require_clean_d_state",
            "require_no_oom_recent", "require_no_swap_pressure",
        ):
            if admission[key] is not True:
                errors.append(f"admission.{key} must be true")

    limits = policy["per_job_limits"]
    if _exact_keys(limits, JOB_LIMIT_KEYS, "per_job_limits", errors):
        exact_limits = {
            "cpu_slots": 1, "memory_gib": 4, "io_slots": 1, "gpu_slots": 0,
            "wallclock_seconds": 1800, "max_retries": 0,
            "priority": "low", "network_access": "none",
        }
        for key, expected in exact_limits.items():
            if limits[key] != expected:
                errors.append(f"per_job_limits.{key} must equal {expected!r}")

    workers = policy["workers"]
    if not isinstance(workers, dict):
        errors.append("workers must be an object")
        return errors
    if set(workers) != EXPECTED_WORKERS:
        errors.append(f"workers must be exactly {sorted(EXPECTED_WORKERS)}")
        return errors

    machine_ids: set[str] = set()
    coordinator_machine_id = policy["coordinator_machine_id"]
    if isinstance(coordinator_machine_id, str) and MACHINE_ID_RE.fullmatch(coordinator_machine_id):
        machine_ids.add(coordinator_machine_id)
    instance_ids: set[str] = set()
    private_addresses: set[str] = set()
    coordinator_address = policy["coordinator_private_address"]
    if isinstance(coordinator_address, str):
        private_addresses.add(coordinator_address)
    for worker_id in sorted(EXPECTED_WORKERS):
        worker = workers[worker_id]
        if not _exact_keys(worker, WORKER_KEYS, f"workers.{worker_id}", errors):
            continue
        if not isinstance(worker["machine_id"], str) or not MACHINE_ID_RE.fullmatch(worker["machine_id"]):
            errors.append(f"workers.{worker_id}.machine_id must be 32 lowercase hexadecimal characters")
        elif worker["machine_id"] in machine_ids:
            errors.append(f"workers.{worker_id}.machine_id must be unique")
        else:
            machine_ids.add(worker["machine_id"])

        if not isinstance(worker["instance_id"], str) or not INSTANCE_ID_RE.fullmatch(worker["instance_id"]):
            errors.append(f"workers.{worker_id}.instance_id must be a provider instance ID")
        elif worker["instance_id"] in instance_ids:
            errors.append(f"workers.{worker_id}.instance_id must be unique")
        else:
            instance_ids.add(worker["instance_id"])

        address = worker["private_address"]
        _private_ip(address, f"workers.{worker_id}.private_address", errors)
        if isinstance(address, str):
            if address in private_addresses:
                errors.append(f"workers.{worker_id}.private_address must be unique")
            private_addresses.add(address)

        if worker["availability_zone"] != policy["coordinator_az"]:
            errors.append(f"workers.{worker_id} must be in the coordinator availability zone")
        if worker["worker_class"] != "compute":
            errors.append(f"workers.{worker_id}.worker_class must be compute")
        if worker["enabled"] is not False:
            errors.append(f"workers.{worker_id}.enabled must remain false in the checked-in template")
        if worker["scratch_root"] not in roots:
            errors.append(f"workers.{worker_id}.scratch_root must be in allowed_scratch_roots")
        for key, expected in (
            ("max_cpu_slots", 1), ("max_memory_gib", 4),
            ("max_io_slots", 1), ("max_gpu_slots", 0),
        ):
            if worker[key] != expected:
                errors.append(f"workers.{worker_id}.{key} must equal {expected}")
        if not isinstance(worker["tags"], dict):
            errors.append(f"workers.{worker_id}.tags must be an object")
        for key in ("requires_vpc_only", "requires_mtls",
                    "requires_signed_receipts", "requires_fenced_lease"):
            if worker[key] is not True:
                errors.append(f"workers.{worker_id}.{key} must be true")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policy", type=Path)
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args(argv)
    try:
        policy = json.loads(args.policy.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"INVALID POLICY FILE: {exc}", file=sys.stderr)
        return 2
    errors = validate_x48_hub_four_x24_policy(policy)
    report = {"valid": not errors, "errors": errors}
    if args.as_json:
        print(json.dumps(report, sort_keys=True, indent=2))
    elif errors:
        for error in errors:
            print(f"FAIL: {error}")
    else:
        print("PASS: disabled X48 + four-X24 policy template satisfies strict admission bounds")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
